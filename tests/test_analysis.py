import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import numpy as np

from scripts import ensemble_density_analysis_v22 as kde
from scripts import import_zenodo as archive

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples"


class Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.file = self.folder / "SI.zip"

    def test_analysis(self):
        cmd = [
            sys.executable,
            kde.__file__,
            EXAMPLE / "trajectory.xyz",
            EXAMPLE / "weights.dat",
            "1",
        ]
        result = subprocess.run(
            cmd, cwd=self.folder, check=True, capture_output=True, text=True
        )
        self.assertIn("Neff 2.66666667", result.stdout)
        self.assertEqual(len(list(self.folder.glob("*.cube"))), 5)
        for suffix, expected in [
            ("density", 1),
            ("gaussian", 1),
            ("difference_density_gaussian", 0),
            ("difference_weighted_uniform", 0),
        ]:
            lines = (self.folder / f"atom_1_{suffix}.cube").read_text().splitlines()
            grid = [line.split() for line in lines[3:6]]
            volume = abs(np.linalg.det(np.array([r[1:] for r in grid], float)))
            values = np.fromstring(" ".join(lines[7:]), sep=" ")
            self.assertEqual(values.size, np.prod([int(r[0]) for r in grid]))
            self.assertAlmostEqual(values.sum() * volume, expected, places=7)

    def test_moments(self):
        xyz, _ = kde.read_xyz_trajectory(EXAMPLE / "trajectory.xyz", 1)
        mean, cov = kde.weighted_mean_cov(xyz, np.array([0.25, 0.5, 0.25]))
        np.testing.assert_allclose(mean, 0)
        np.testing.assert_allclose(cov, np.diag([0.005, 0, 0]))

    def test_wrong_atom(self):
        with self.assertRaises(ValueError):
            kde.read_xyz_trajectory(EXAMPLE / "trajectory.xyz", 2)

    def test_archive(self):
        with zipfile.ZipFile(self.file, "w") as z:
            for name in archive.REQUIRED:
                z.writestr("a/" + name, b"one  \r\n")
            z.writestr("b/MD_MaxEntro_blas.py", b"two\n")
            z.writestr("b/unrelated.exe", b"skip")
        out = self.folder / "published"
        with self.assertRaises(ValueError):
            archive.export(self.file, out)
        self.assertFalse(out.exists())
        md5 = hashlib.md5(self.file.read_bytes(), usedforsecurity=False).hexdigest()
        with patch.object(archive, "CHECKSUM", md5):
            archive.export(self.file, out)
            with self.assertRaises(FileExistsError):
                archive.export(self.file, out)
        self.assertEqual((out / "a/MD_MaxEntro_blas.py").read_bytes(), b"one  \r\n")
        self.assertEqual((out / "b/MD_MaxEntro_blas.py").read_bytes(), b"two\n")
        self.assertEqual(
            len(json.loads((out / "manifest.json").read_text())["files"]), 5
        )
        self.assertFalse((out / "b/unrelated.exe").exists())

    def test_paths(self):
        with zipfile.ZipFile(self.file, "w") as z:
            z.writestr("../MD_MaxEntro_blas.py", b"")
        with self.assertRaisesRegex(ValueError, "Unexpected archive member"):
            archive.collect(self.file)

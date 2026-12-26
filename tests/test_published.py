"""Integrity checks and a synthetic zero-residual case for each unmodified optimizer."""

import ast
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

PUBLISHED = Path(__file__).resolve().parents[1] / "published"
CASES = {
    "programs/4_Refinement": 3569,
    "2_Mercaptopyridone/MD_reweighting": 8374,
}


class Published(unittest.TestCase):
    def test_inventory(self):
        manifest = json.loads((PUBLISHED / "manifest.json").read_bytes())
        self.assertEqual(manifest["md5"], "78828b10d5e47490e9d9db4ac1acd61a")
        expected = {f["path"]: f for f in manifest["files"]}
        actual = {
            p.relative_to(PUBLISHED).as_posix()
            for p in (PUBLISHED / "SI_zip").rglob("*")
            if p.is_file() and p.suffix in (".py", ".txt")
        }
        self.assertEqual(set(expected), actual)
        self.assertEqual(len(expected), 28)
        for name, record in expected.items():
            raw = (PUBLISHED / name).read_bytes()
            self.assertEqual(len(raw), record["bytes"], name)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), record["sha256"], name)
            if name.endswith(".py"):
                ast.parse(raw, filename=name)

    def test_original_optimizers(self):
        for case, count in CASES.items():
            script = PUBLISHED / "SI_zip" / case / "MD_MaxEntro_blas.py"
            with self.subTest(case=case), tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                indices = [
                    f"{i // 900 + 1} {i // 30 % 30} {i % 30}" for i in range(count)
                ]
                # Frames (1+i) and (3-i) give mean F=2 and I=4 throughout.
                (work / "exp.hkl").write_text(
                    "".join(f"{hkl} 4 0.04\n" for hkl in indices)
                )
                (work / "Flist.txt").write_text(
                    "STEP 1\n"
                    + "".join(f"{hkl} 1 1\n" for hkl in indices)
                    + "STEP 2\n"
                    + "".join(f"{hkl} 3 -1\n" for hkl in indices)
                )
                env = dict(
                    os.environ,
                    NUMBA_NUM_THREADS="1",
                    OPENBLAS_NUM_THREADS="1",
                    OMP_NUM_THREADS="1",
                )
                result = subprocess.run(
                    [sys.executable, str(script)],
                    env=env,
                    cwd=work,
                    capture_output=True,
                    text=True,
                    timeout=90,
                    check=True,
                )
                self.assertIn("CONVERGED", result.stdout)
                np.testing.assert_allclose(
                    np.loadtxt(work / "r1_weights.dat"), [0.5, 0.5], rtol=0, atol=1e-12
                )
                hkl = np.loadtxt(work / "r1_maxent.hkl")
                self.assertEqual(hkl.shape, (count, 5))
                np.testing.assert_array_equal(
                    hkl[:, :3], np.loadtxt(work / "exp.hkl")[:, :3]
                )
                np.testing.assert_allclose(hkl[:, 3], 4.0)
                np.testing.assert_allclose(hkl[:, 4], 0.04)

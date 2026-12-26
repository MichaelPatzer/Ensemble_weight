"""Retrieve only selected published sources from Michael Patzer's SI.zip."""

import argparse
import hashlib
import json
import shutil
import tempfile
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.error import URLError
from urllib.request import urlopen

URL = "https://zenodo.org/records/24365190/files/SI.zip?download=1"
# Published Zenodo transport checksum. Never execute downloaded code here.
CHECKSUM = "78828b10d5e47490e9d9db4ac1acd61a"
REQUIRED = {
    "MD_MaxEntro_blas.py",
    "xyz2MDxtb2.py",
    "write_stdin_tonto.py",
    "stdout2Flist.py",
}
EXTRA = {
    "README.txt",
    "write_stdin_tonto_2.py",
    "write_stdin_tonto_HKL.py",
    "write_stdin_tonto_append.py",
    "Flist2Fmerge.py",
    "stdout2HKLF4.py",
    "mean.py",
    "meanF2HKLF4.py",
    "mean_full.py",
    "ref_code.py",
    "average.py",
    "prepare.py",
    "list.py",
    "ensemble_density_analysis_v2.py",
    "ensemble_density_analysis_v3.py",
}


def verify(path):
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, lambda: hashlib.md5(usedforsecurity=False))
    if digest.hexdigest() != CHECKSUM:
        raise ValueError("SI.zip differs from the published Zenodo checksum")


def collect(archive):
    selected = {}
    with zipfile.ZipFile(archive) as source:
        for info in source.infolist():
            member = PurePosixPath(info.filename)
            if (
                info.is_dir()
                or member.name not in REQUIRED | EXTRA
                or "__MACOSX" in member.parts
            ):
                continue
            if (
                member.is_absolute()
                or ".." in member.parts
                or "\\" in info.filename
                or ":" in info.filename
                or member in selected
                or info.file_size > 5_000_000
            ):
                raise ValueError(f"Unexpected archive member: {info.filename}")
            selected[member] = source.read(info)
    names = Counter(p.name for p in selected)
    missing = REQUIRED - names.keys()
    if missing or names["MD_MaxEntro_blas.py"] != 2:
        raise ValueError(f"Unexpected script inventory: {names}")
    return selected


def export(archive, out):
    verify(archive)
    selected = collect(archive)
    out.mkdir(exist_ok=False)
    report = []
    for path, data in sorted(selected.items()):
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        report.append(
            {
                "path": str(path),
                "sha256": hashlib.sha256(data).hexdigest(),
                "bytes": len(data),
            }
        )
        print(path)
    manifest = {"source": URL, "md5": CHECKSUM, "files": report}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    optimizers = {
        data for p, data in selected.items() if p.name == "MD_MaxEntro_blas.py"
    }
    print(
        "Optimizer copies are byte-identical."
        if len(optimizers) == 1
        else "Optimizer copies differ. Keep both original paths."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive", type=Path, help="Local SI.zip instead of downloading"
    )
    parser.add_argument("--output", type=Path, default=Path("published"))
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a new output directory")
    if args.archive:
        export(args.archive, args.output)
        return
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "SI.zip"
        try:
            with urlopen(URL, timeout=180) as src, path.open("wb") as dest:
                shutil.copyfileobj(src, dest, 1024 * 1024)
        except (URLError, TimeoutError) as error:
            parser.error(
                f"Zenodo download failed ({error}). Use --archive /path/to/SI.zip"
            )
        export(path, args.output)


if __name__ == "__main__":
    main()

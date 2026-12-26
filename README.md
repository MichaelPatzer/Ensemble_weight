# Ensemble_weight

Michael Patzer • [Physical Chemistry Chemical Physics (2026)](https://doi.org/10.1039/D6CP03492F) • [Zenodo data and scripts](https://zenodo.org/records/24365190)

**Structure-factor-based reweighting of molecular dynamics ensembles for atomic displacement modelling in X-ray diffraction**

This branch includes the original repository's v22 atomic density analysis,
a synthetic example and a selective importer for the published scripts.
The optimizer and the ORCA/Tonto helpers reside in the Zenodo archive.
The v22 analysis takes existing frame weights as input.

## Run the density example

Tested with Python 3.12. Run from the repository root in a fresh environment.

    python3 -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    mkdir demo && cd demo
    python ../scripts/ensemble_density_analysis_v22.py ../examples/trajectory.xyz ../examples/weights.dat 1
    cd ..

The three frames contain a single H site at x = −0.10, 0 and +0.10 Å.
The normalized weights are 0.25, 0.50 and 0.25. Expect a weighted mean
of zero, Uxx = 0.005 Å² before smoothing and an effective sample size
of 2.66666667 using the inverse sum of squared weights.

Supply aligned XYZ frames in Å with identical atom order. Use a single
column of finite, nonnegative weights in matching frame order, with
positive sum. Atom numbers start at 1. Use separate output directories
to avoid overwriting a previous run.

Each atom produces five Cube files and a statistics report. The weighted
KDE and Gaussian reference have unit integral. The reference covariance
includes the isotropic kernel variance (0.05 Å)² on each diagonal.
The two signed differences compare the KDE with the Gaussian and
with the uniform ensemble. The regularized ratio is dimensionless and
unreliable in the tails. Cube coordinates use bohr and densities use
bohr⁻³. The marker at the weighted mean is a dummy H.

## Recover the published refinement scripts

From the repository root, use either command with Python 3.11 or newer.

    python scripts/import_zenodo.py

Or use a previously downloaded copy of the [447.7 MB SI.zip](https://zenodo.org/records/24365190/files/SI.zip?download=1).

    python scripts/import_zenodo.py --archive /path/to/SI.zip

The importer checks Zenodo's published MD5 for file integrity, keeps
the directory hierarchy and writes exact bytes and a SHA-256 manifest
under a fresh published/ directory. It only copies selected Python and
README files. It does not execute archive members. Preserve the full
archive separately for ORCA inputs, experimental data, coordinates and
site-specific job scripts.

| File in SI.zip | Role |
| --- | --- |
| xyz2MDxtb2.py | Prepare MD inputs |
| write_stdin_tonto.py | Prepare Tonto input |
| stdout2Flist.py | Collect structure factors |
| MD_MaxEntro_blas.py | Optimize frame weights |

The archive lists two copies of MD_MaxEntro_blas.py. One is under
programs/4_Refinement and the other under 2_Mercaptopyridone/MD_reweighting.
Both are listed as 7.8 kB. Only a byte comparison can establish identity.
Check the paths and hashes in published/manifest.json and follow the
instructions for the matching case. Keep experimental reflections and
calculated structure factors in corresponding order. Review local paths
and external dependencies before running archived code. The pinned
requirements cover the v22 example only.

## Provenance and test scope

The published archive is credited to Michael Patzer, [Zenodo record
24365190](https://zenodo.org/records/24365190), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
This attribution applies to the archived material. The v22 file in GitHub
is retained separately from the earlier density scripts in SI.zip.

Tests exercise v22 including Cube integration and verify the importer's
handling of synthetic ZIP fixtures, duplicate basenames, corrupt checksums
and unsafe paths. The actual archive import and the complete published
refinement have yet to be verified in this branch.

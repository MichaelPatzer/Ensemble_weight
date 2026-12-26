# Ensemble_weight

Michael Patzer • [Physical Chemistry Chemical Physics (2026)](https://doi.org/10.1039/D6CP03492F) • [Zenodo data and scripts](https://zenodo.org/records/24365190)

**Structure-factor-based reweighting of molecular dynamics ensembles for atomic displacement modelling in X-ray diffraction**

[Original scripts](published/SI_zip/programs/) · [Source checksums](published/manifest.json) · [Analysis example](#run-the-density-example)

This branch includes 24 original Python files and four README files from
Zenodo record 24365190. Directory names, whitespace, and line endings are
preserved. The GitHub v22 density analysis remains separate from the archived
v2 and v3 scripts.

## Published workflow

| Step | Original files |
| --- | --- |
| 1. Prepare MD inputs | [xyz2MDxtb2.py](published/SI_zip/programs/1_ORCA_MD/xyz2MDxtb2.py) and [instructions](published/SI_zip/programs/1_ORCA_MD/README.txt) |
| 2. Align the trajectory | [average.py and ref_code.py](published/SI_zip/programs/2_correct_trajectory/) |
| 3. Calculate structure factors | [write_stdin_tonto.py](published/SI_zip/programs/3_R_calculate_F_calc/INPUT/write_stdin_tonto.py), [stdout2Flist.py](published/SI_zip/programs/3_R_calculate_F_calc/program_final/stdout2Flist.py) and [instructions](published/SI_zip/programs/3_R_calculate_F_calc/README.txt) |
| 4. Refine frame weights | [MD_MaxEntro_blas.py](published/SI_zip/programs/4_Refinement/MD_MaxEntro_blas.py) and [instructions](published/SI_zip/programs/4_Refinement/README.txt) |
| 5. Analyse atomic displacements | [archived v3](published/SI_zip/programs/5_Analysis/ensemble_density_analysis_v3.py) or [GitHub v22](scripts/ensemble_density_analysis_v22.py) |

The two archived optimizer files differ only in the following assignments.

| Source | n_reflections | lambda_reg |
| --- | ---: | ---: |
| [General refinement](published/SI_zip/programs/4_Refinement/MD_MaxEntro_blas.py) | 3569 | 0.01 |
| [2-Mercaptopyridone](published/SI_zip/2_Mercaptopyridone/MD_reweighting/MD_MaxEntro_blas.py) | 8374 | 0.00 |

Use a separate working directory with exp.hkl and Flist.txt. The optimizer
reads whitespace-separated h, k, l and intensity from each nonempty
experimental line. Each STEP in Flist.txt must be followed by exactly
n_reflections rows of h, k, l, real and imaginary components. Ensure all
frames have matching HKL order. The original code compares only the first
frame against the experimental list. Run the desired script by absolute
path from the working directory. It writes r1_weights.dat and r1_maxent.hkl.
Make parameter changes in a working copy to preserve the published files.

For the full data, supporting shell scripts, basis sets, input templates
and example calculations, use the [complete SI.zip](https://zenodo.org/records/24365190/files/SI.zip?download=1).
Review site-specific settings and external software requirements before use.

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

## Verify provenance

[Zenodo record 24365190](https://doi.org/10.5281/zenodo.24365190) by Michael
Patzer is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
This attribution covers the archived material. The files under published/SI_zip
are an unchanged selection. The manifest is generated separately.

[Archive verification run](https://github.com/MichaelPatzer/Ensemble_weight/actions/runs/52017862059)
checked the complete SI.zip against Zenodo MD5
`78828b10d5e47490e9d9db4ac1acd61a` before extraction. To repeat the
comparison in a fresh directory, use Python 3.11 or newer from the repository root.

    python scripts/import_zenodo.py --output zenodo-check
    diff -r published zenodo-check

Pass `--archive /path/to/SI.zip` to reuse a local copy. The importer
preserves the original folder hierarchy and never executes archive members.

The tests check the individual SHA-256 digests, parse all archived Python
sources and run both unmodified optimizers on synthetic two-frame inputs
at their original reflection counts. The known complex mean gives I = 4,
uniform weights and zero residual. The suite also checks the v22 Cube
integrals and archive handling. These checks do not reproduce the experimental
case studies or run ORCA and Tonto.

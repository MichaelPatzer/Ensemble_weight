### Running MD_MaxEntro_blas.py

To run `MD_MaxEntro_blas.py`, adjust the following parameters in the script:

```python
n_reflections = 3569

flist_file = "Flist.txt"
exp_file   = "exp.hkl"

learning_rate = 1e-2
n_iterations  = 100000

lambda_reg = 0.01
```

You need an `exp.hkl` file containing the experimental reflection data in HKLF4 format.

The `lambda_reg` parameter can be adjusted to use a different 
regularisation strength depending on the system and the desired refinement.

Files generated: "r1_weights.dat" and "r1_maxent.hkl"
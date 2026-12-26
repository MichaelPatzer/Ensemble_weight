### Workflow

1. Run `prepare.py`  
   This script processes the `traj_mol_sm_corrected.xyz` folder and 
generates the input data required to calculate F_calc.

2. Run `bash_prep_loop.tonto`  
   This script uses `HKL.txt` from the `INPUT` folder, together with `input.txt` and 
`write_stdin_tonto.py`, to generate the standard input file for Tonto.

3. Run Tonto  
   Execute Tonto in the desired working directory.

4. Run `bash_Flist.sh`  
   This script generates `Flist.txt`, containing the calculated structure factors (F_calc).

5. Proceed with the refinement  
   Use the generated `Flist.txt` as input for the next refinement step.
### Trajectory correction

This step corrects the trajectory as described in the Supporting Information.

1. You need the trajectory of the molecule in the asymmetric unit (`traj_mol_sm.xyz`) 
and the reference structure (`REF.xyz`), e.g. obtained from a Hirshfeld Atom Refinement.

2. Rename `traj_mol_sm.xyz` to `traj.xyz`.

3. Run `average.py` to calculate the average structure from `traj.xyz`. 
The resulting file is `avg.xyz`.

4. Rename `avg.xyz` to `OPT.xyz`.

5. Run `ref_code.py` to correct the trajectory so that its average structure matches `REF.xyz`.
File generated is "traj_mol_sm_corrected.xyz" needed for the next step.

6. Verify that the correction was successful by running `average.py` again and 
checking whether the resulting average structure matches `REF.xyz`.
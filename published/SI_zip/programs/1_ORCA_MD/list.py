file = open('traj_mol.xyz')
tmp = []

for line in file:
    tmp.append(line.strip())
file.close()

traj_mol = open("traj_mol_sm.xyz", "w")

for k in range(0,len(tmp)):
     if 'ORCA AIMD' in tmp[k]:
         traj_mol.write('12')
         traj_mol.write('\n')
         traj_mol.write(str(tmp[k]))
         traj_mol.write('\n')
         traj_mol.write(tmp[k+1])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+2])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+3])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+4])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+5])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+6])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+7])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+8])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+9])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+10])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+11])
         traj_mol.write('\n')
         traj_mol.write(tmp[k+12])
         traj_mol.write('\n')

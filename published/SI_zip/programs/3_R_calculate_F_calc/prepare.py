from math import *
import subprocess

file = open('traj_mol_sm_corrected.xyz')
tmp = []

for line in file:
    tmp.append(line.strip())
file.close()

O = 0
#k = 1
for k in range(0,len(tmp)):
    if 'corrected' in tmp[k]:
         gain = ['mkdir',' ', str(O)]
         trennzeichen = ''
         mkdir_command = trennzeichen.join(gain)
         subprocess.call(str(mkdir_command), shell = True)
         tonto_xyz = open("tonto.xyz", "w")
         tonto_xyz.write('12')
         tonto_xyz.write('\n')
         tonto_xyz.write(str(tmp[k]))
         tonto_xyz.write('\n')
         for i in range(k+1,k+13):
             tonto_xyz.write(tmp[i])
             tonto_xyz.write('\n')
         tonto_xyz.close()
         gain2 = ['mv tonto.xyz',' ' ,str(O)]
         trennzeichen = ''
         move_command = trennzeichen.join(gain2)
         subprocess.call(str(move_command), shell = True)
         O = O + 1

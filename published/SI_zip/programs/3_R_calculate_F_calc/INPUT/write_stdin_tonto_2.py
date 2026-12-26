from math import *

print('')
print('                   ########################          ')
print('                   #   WRITE TONTO INPUT  #          ')
print('                   ########################          ')
print('')
print('        --- A routine for writing TONTO Input File ---    ')
print('')


#1. Koordinaten-File wird zeilenweise eingelesen------------------------------------------------

print('')
coord = input('name of xyz-File:')

file = open(str(coord))
tmp = []

for line in file:
    tmp.append(line.strip())

#2. Eingabe aller erforderlichen Parameter------------------------------------------------------

name = input('name of the calculation:')
print('')
prec = input('real_precision [4]:')
print('')
charge = input('charge [0]:')
print('')
mult = input('multiplicity [1]:')
print('')
basis = input('Basissatz [def2-TZVPP]:')
print('')
group = input('space group:')
print('')
print('!unit cell information:')
print('')
alpha = input('alpha:')
beta = input('beta:')
gamma = input('gamma:')
a = input('a:')
b = input('b:')
c = input('c:')

print('')
wave = input('wavelength [Mo: 0.71073]:')

h = input('Input h from -h to +h:')
k = input('Input k from -k to +k:')
l = input('Input l from -l to +l:')

#3. Erzeugung des Tonto_Input_Files--------------------------------------------------------------

f = open("stdin", "w")

f.write('{')
f.write('\n')
f.write('\n   name=       ' + str(name))
f.write('\n')
f.write('\n   output_style_options= {')
f.write('\n      real_precision= ' + str(prec))
f.write('\n   }')
f.write('\n')
f.write('\n basis_name= ' + str(basis))
f.write('\n')
f.write('\n')
f.write('\n   charge=  ' + str(charge))
f.write('\n   multiplicity=  ' + str(mult))
f.write('\n')
f.write('\n')
f.write('\n   atoms= {')
f.write('\n')
f.write('\n   keys= { label= { units= angstrom } pos= }')
f.write('\n')
f.write('\n   data= {')

for u in range(2,len(tmp)):
    f.write('\n' + str(tmp[u]))

f.write('\n      }')
f.write('\n')
f.write('\n   }')
f.write('\n')
f.write('\n   becke_grid = {')
f.write('\n      set_defaults')
f.write('\n      accuracy= high')
f.write('\n   }')
f.write('\n')
f.write('\n   scfdata= {')
f.write('\n')
f.write('\n      initial_density= promolecule')
f.write('\n      kind=            rks')
f.write('\n')
f.write('\n      dft_exchange_functional= b3lypgx')
f.write('\n      dft_correlation_functional= b3lypgc')
f.write('\n      direct=          on')
f.write('\n      convergence= 0.000001')
f.write('\n      diis= { convergence_tolerance= 0.000001 }')
f.write('\n')
f.write('\n      output= NO')
f.write('\n      output_results= YES')
f.write('\n   }')
f.write('\n')
f.write('\n   scf')
f.write('\n   make_scf_density_matrix')
f.write('\n!  delete_scf_archives')
f.write('\n   crystal= {')
f.write('\n')
f.write('\n     spacegroup= { HM_symbol=   "'+ str(group) +'" }')
f.write('\n')
f.write('\n     unit_cell= {')
f.write('\n     angles=      ' + str(alpha) + ' ' + str(beta) + ' ' + str(gamma) +'      Degree')
f.write('\n     dimensions=  ' + str(a) + ' ' + str(b) + ' ' + str(c) +'     angstrom')
f.write('\n    }')
f.write('\n')
f.write('\n     xray_data= {')
f.write('\n')
f.write('\n       wavelength= ' + str(wave))
f.write('\n       thermal_smearing_model= stewart')
f.write('\n       partition_model= gaussian')
f.write('\n       optimise_extinction= false')
f.write('\n')
f.write('\n       reflection_data=  {')
f.write('\n')
f.write('\n       keys= { h= k= l= }')
f.write('\n')
f.write('\n       data= {')

h = int(h)*2 + 1
k = int(k)*2 + 1
l = int(l)*2 + 1

for x in range(0,int(l)):
   for y in range(0,int(k)):
      for z in range(0,int(h)):
           j = z-(int(h)-1)/2
           i = y-(int(k)-1)/2
           m = x-(int(l)-1)/2
           j = int(j)
           i = int(i)
           m = int(m)
           if j==0 and i==0 and m==0:
              continue
           else:
              f.write('\n' + str(j)+ ' ' + str(i) + ' ' +  str(m))

f.write('\n         }')
f.write('\n       }')
f.write('\n')
f.write('\n       show_refinement_output= NO ! Remove reflection output')
f.write('\n')
f.write('\n     }')
f.write('\n   }')
f.write('\n')
f.write('\n   atoms= {')
f.write('\n')
f.write('\n      keys= {')
f.write('\n         { thermal_axis_system= crystal  units= angstrom^2 }')
f.write('\n         thermal_tensor=')
f.write('\n      }')
f.write('\n')
f.write('\n      altered_data= {')

for g in range(0, int(tmp[0])):
        i = int(g) + 1
        f.write('\n' + ' ' + str(i) + '  '  + '0.003' + '  ' +  '0.003' + '  ' + '0.003' + '  ' +  '0.0' + '  ' + '0.0' + '  ' + '0.0' + ' \
 ')

f.write('\n      }')
f.write('\n   }')
f.write('\n')
f.write('\n   read_archive molecular_orbitals restricted')
f.write('\n   make_scf_density_matrix')
f.write('\n')
f.write('\n   put')
f.write('\n   put_structure_factors')
f.write('\n   put_cif')
f.write('\n')
f.write('\n   delete_scf_archives')
f.write('\n')
f.write('\n}')

#4.Ausgabe des Programms 

print('')
print('writing stdin file')





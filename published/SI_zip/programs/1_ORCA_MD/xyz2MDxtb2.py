#!/usr/bin/python3

from math import *
import subprocess
import datetime

time = datetime.datetime.now()
print(time)
date = []
date = str(time).split(' ')

print('')
print('--------------------------------------------------------------------------------------------------')
print('')
print("\033[48;5;236m\033[38;5;231mWrite an ORCA input file \033[38;5;208m-- for MD calculation\033[0;0m")
print("\033[48;5;236m\033[38;5;231mby Michael Patzer \033[38;5;208mCore-Shell approximation with XTB2 \033[0;0m")
print('')
print('--------------------------------------------------------------------------------------------------')
print('')
cluster = input("Name of complete cluster xyz file: ")
calculation = input("Name of xyz file that contains the atoms of the cluster without contrains: ")

print('')


############################## Generate INP FILE ###################################

md_input = open('md.inp', "w")

md_input.write('!MD XTB2')
md_input.write('\n')
md_input.write('\n' + '%md')

######## CONSTRAINS ###############


file = open(cluster)
tmp_all = []
for line in file:
    tmp_all.append(line.strip())
file.close()

file = open(calculation)
tmp_md = []
for line in file:
    tmp_md.append(line.strip())
file.close()

liste = open('list_calc.txt', "w")

for p in range(2,len(tmp_md)):
    check = tmp_md[p].split()
    for z in range(2,len(tmp_all)):
        refer = tmp_all[z].split()
        check[1] = round(float(check[1]),4)
        check[2] = round(float(check[2]),4)
        check[3] = round(float(check[3]),4)
        refer[1] = round(float(refer[1]),4)
        refer[2] = round(float(refer[2]),4)
        refer[3] = round(float(refer[3]),4)
        if check[1] == refer[1] and check[2] == refer[2] and check[3] == refer[3]:
            result = int(z) - 2
            liste.write(str(result))
            liste.write('\n')
            break

liste.close()

file = open('list_calc.txt')
tmp_list = []
for line in file:
    tmp_list.append(line.strip())
file.close()

h = 0

check = 'falsch'

for j in range(0,len(tmp_all)-2):
    for b in range(0,len(tmp_list)):
        total = int(tmp_list[b])
        if j == total:
            check = 'wahr'
            break
    if 'falsch' in check:
        md_input.write('\n' +'    constraint add Cartesian ' + str(j))
    check = 'falsch'
    
######### CONTRAINS END ###############
        
md_input.write('\n' +'  initvel 2_K')
md_input.write('\n' +'  timestep 0.5_fs')
md_input.write('\n' +'  thermostat berendsen 2_K timecon 10.0_fs')
md_input.write('\n' +'  dump position stride 1 filename "trajectory.xyz"')
md_input.write('\n' +'  run 10000')
md_input.write('\n' +'end')
md_input.write('\n')
md_input.write('\n' +'%pal')
md_input.write('\n' +'       nprocs 16')
md_input.write('\n' +'end')
md_input.write('\n' +'')
md_input.write('\n' +'*xyz 0 1')
md_input.write('\n')

file = open(cluster)
tmp = []
for line in file:
    tmp.append(line.strip())
file.close()

for i in range(2,len(tmp)):
    md_input.write(str(tmp[i]))
    md_input.write('\n')

md_input.write('*')    

file = open('traj_mol.xyz')
tmp = []

for line in file:
    tmp.append(line.strip())
file.close()

equil = open("equil.xyz", "w")

for k in range(0,len(tmp)):
     if 'ORCA AIMD' in tmp[k]:
         equil.write('8')
         equil.write('\n')
         equil.write(str(tmp[k]))
         equil.write('\n')
         for i in range(k+1,k+9):
             equil.write(tmp[i])
             equil.write('\n')
         break
        
mean = open("mean.xyz", "w")
     
det = len(tmp)/10
print(det)

total_x = 0
total_y = 0
total_z = 0

for b in range(1,int(det)):
    for q in range(0,len(tmp)):
        if 'ORCA AIMD' in tmp[q]:
            mean.write('8')
            mean.write('\n')
            mean.write('\n')
            for l in range(0,8):
                name = tmp[q+l+1].split()
                mean.write(str(name[0]))
                for N in range(0,b):
    #               print(tmp[q+l+1+N*10])
                    coord_x = tmp[q+l+1+N*10].split()
                    total_x = total_x + float(coord_x[1])
                mean_x = total_x/float(b)
                mean.write(' '+ str(mean_x) + ' ')
                total_x = 0
                mean_x = 0
                for N in range(0,b):
                    coord_y = tmp[q+l+1+N*10].split()
                    total_y = total_y + float(coord_y[2])
                mean_y = total_y/float(b)
                mean.write(' '+ str(mean_y) + ' ')
                total_y = 0
                mean_y = 0
                for N in range(0,b):
                    coord_z = tmp[q+l+1+N*10].split()
                    total_z = total_z + float(coord_z[3])
                mean_z = total_z/float(b)
                mean.write(' '+ str(mean_z) + ' ')
                total_z = 0
                mean_z = 0
                mean.write('\n')
            break    
            
         

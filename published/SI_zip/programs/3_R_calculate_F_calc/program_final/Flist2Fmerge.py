file = open('Flist.txt')
tmp = []

for line in file:
    tmp.append(line.strip())
file.close()

mean = open("mean_Flist.txt", "w")
     
det = len(tmp)/18421
print(det)

total_x = 0
total_y = 0
total_z = 0

#for b in range(1,int(det)):
b = int(det)

for q in range(0,len(tmp)):
    if 'STEP' in tmp[q]:
        mean.write('STEP')
        mean.write('\n')
        for l in range(0,18420):
            name = tmp[q+l+1].split()
            mean.write(str(name[0]) + ' ' + str(name[1]) + ' ' +  str(name[2]))
            for N in range(0,b):
#               print(tmp[q+l+1+N*10])
                coord_x = tmp[q+l+1+N*18421].split()
                total_x = total_x + float(coord_x[3])
            mean_x = total_x/float(b)
            mean.write(' '+ str(mean_x) + ' ')
            total_x = 0
            mean_x = 0
            for N in range(0,b):
                coord_z = tmp[q+l+1+N*18421].split()
                total_z = total_z + float(coord_z[4])
            mean_z = total_z/float(b)
            mean.write(' '+ str(mean_z) + ' ')
            total_z = 0
            mean_z = 0
            mean.write('\n')
        break

            
         

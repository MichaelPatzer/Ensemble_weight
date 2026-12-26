from math import *

#1. File wird zeilenweise eingelesen und in eine Matrix unterteilt

file = open('stdout')
tmp = []

for line in file:
    tmp.append(line.strip())
file.close()

for k in range(len(tmp)):
    tmp[k]=tmp[k].split()

#2. Formatierte Ausgabe im HKLF4 Format (1234123412341234567812345678)
    
for x in range(8,1000000):
     a = tmp[len(tmp)-x][1]
     b = tmp[len(tmp)-x][2]
     c = tmp[len(tmp)-x][3]
     d = (float(tmp[len(tmp)-x][6])**2 + float(tmp[len(tmp)-x][7])**2) * 0.1
     e = d * 0.01
     print("%4i %3i %3i %7.3f %7.3f" % (int(a), int(b), int(c), float(d), float(e)))
     if int(tmp[len(tmp)-x][0]) == 1.0:
         break
         
     



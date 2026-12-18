from __future__ import print_function
import sys, os
import time
from ctypes import *
import numpy as np
import matplotlib.pyplot as plt

with open("Dati.bin", "rb") as f:
        B_image=f.read()

Zeri = np.zeros(1536)
Count = 0

for i in range(1536):
    Zeri[i] = B_image[i]-B_image[i+1536]
    if Zeri[i] != 0 :
        Count += 1
        #print(Zeri[i])
    
print(np.mean(Zeri), '\n Numero di item diversi da 0: ', Count)

plt.hist(Zeri, bins = 200, range = (-200,200), log = True)
plt.savefig('IstogrammaProvaA.png')
plt.show()

Count = 0

for i in range(1536):
    Zeri[i] = B_image[i+68*1536]-B_image[i+69*1536]
    if Zeri[i] != 0 :
        Count += 1
        #print(Zeri[i])
    
print(np.mean(Zeri), '\n Numero di item diversi da 0: ', Count)

plt.hist(Zeri, bins = 200, range = (-200,200), log = True)
plt.savefig('IstogrammaProvaB.png')
plt.show()

Count = 0

for i in range(1536):
    Zeri[i] = B_image[i+600*1536]-B_image[i+601*1536]
    if Zeri[i] != 0 :
        Count += 1
        #print(Zeri[i])
    
print(np.mean(Zeri), '\n Numero di item diversi da 0: ', Count)

plt.hist(Zeri, bins = 200, range = (-200,200), log = True)
plt.savefig('IstogrammaProvaC.png')
plt.show()

'''
M_M_image = np.empty((0, 1536), np.int16)

    #for i in range (0, B_image.size, 2):
    #print(B_image[i]+(B_image[i+1]<<8), '\n')
for j in range(1024):
    riga = np.array([])
    for k in range (0, 1536*2, 2):
        riga = np.append(riga, [B_image[k+2*j*1536]+(B_image[k+1+2*j*1536]<<8)])

    if j<260 and j>=250 :
    #print(j, ' - ', riga)
        M_M_image = np.r_[M_M_image, [riga]]
'''

#l'elemento [x,y] è composto da B[2*x*1536+2*y]+B[2*x*1536+2*y+1]<<8
M_PBP_image = np.zeros((1024,1536))
for x in range(1024):
    for y in range(1536):
        M_PBP_image[x,y] = B_image[2*x*1536+2*y]+(B_image[2*x*1536+2*y+1]<<8)

'''
Zeri2 = np.zeros(766)

Count = 0

for i in range(766):
    Zeri2[i] = M_PBP_image[0, i] - M_PBP_image[0, i+766]
    if Zeri2[i] != 0:
        Count +=1

print(np.mean(Zeri), '\n Numero di item diversi da 0: ', Count)

plt.hist(Zeri, bins = 200, range = (-200,200), log = True)
plt.savefig('IstogrammaProvaD.png')
plt.show()

M_PBP_image2 = np.zeros((1536,1024))
for X in range(1536):
    for Y in range(1024):
        M_PBP_image2[X,Y] = B_image[2*Y*1024+2*X]+(B_image[2*Y*1024+2*X+1]<<8)


plt.imshow(M_M_image, origin = 'lower', cmap = 'Greys')
plt.colorbar()
plt.savefig('Immagine_Prova_Manuale.png')
plt.show()
'''
plt.imshow(M_PBP_image, cmap = 'Greys')
plt.plot([0,1535], [61, 61], color = 'red')
plt.colorbar()
plt.savefig('Immagine_Prova_PixelByPixel.png')
plt.show()

plt.imshow(M_PBP_image2, cmap = 'Greys')
#plt.plot([0,1024], [61, 61], color = 'red')
plt.colorbar()
plt.savefig('Immagine_Prova_PixelByPixel_Inv.png')
plt.show()
    
#print(np.mean(M_M_image-M_PBP_image))


'''
Provare a ricostruire la matrice senza dargli limiti predefiniti, aggiungendo finchè ha valori

Controllare accuratamente la conversione (forse farla manualmente), provare a fare np.frombuffer

Controllare se abbiamo invertito le dimensioni (1536x1024 invece che 1024x1536)

Se il problema persiste, potrebbe essere un problema di acquisizione dati, altrimenti vuol dire che era un problema di traduzione

Aggiungere sidebar con il range adatto.

Provare a salvare anche in .fits

Cercare una buona scala cromatica (cmap = 'black', credo, lasciarla in scala lineare)
'''


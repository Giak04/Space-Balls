import time
import numpy

#leggiamo il file contenente gli output della stazione meteo
f = open('dati.txt')

#leggiamo il file e convertiamo l'output in una stringa
esa = str(f.read())
print(esa)

#andiamo a capo con ogni carattere ed eliminiamo gli apostrofi
txt = esa.replace(r'\x', ' ')
txt2 = txt.replace("b'", '')
txt3 = txt2.replace("'", '')

print(txt3)

lettere = txt3.decode('hex')

 

print(lettere)

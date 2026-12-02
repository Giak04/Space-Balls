import serial
import time
import numpy as np
import pandas as pd
from datetime import datetime as dtt
import matplotlib.pyplot as plt


'''
to do:

trasformare lo script in funzione def interact(time) che:
 - inserisci il tempo di presa dati
 - prende il timestamp dal pc
 - fa una misurazione ogni 30 s
 - restituisce dati di temperatura, pressione e umidità
 - mostra la lettura attuale su terminale
 - stampa dati su file csv


'''


ser = serial.Serial('/dev/ttyUSB0', 19200, serial.EIGHTBITS, serial.PARITY_NONE, serial.STOPBITS_ONE, 10 )
print('Porta selezionata: ', ser.name) #definisco la porta seriale e ne stampo il nome, come verifica

Tab_WS = pd.DataFrame(columns=['Tempo', 'Temperatura (°C)', 'Pressione (mBar)', 'Umidità (%)']) #definisce un DataFrame vuoto con le colonne di cui abbiamo bisogno
 
TS, T, P, U = np.array([]), np.array([]), np.array([]), np.array([]) #definisco le colonne vuote

durata = input('Inserire durata presa dati (in secondi): \n')
durata = float(durata) #prendo la durata della presa dati e la converto in double

DeltaT = input('Inserire l’intervallo temporale tra le prese dati (in secondi): \n')
DeltaT = float(DeltaT) #prendo l'intervallo tra le prese dati e lo converto in double'

risposta = b'' #risposta vuota come inizio


#f = open('dati.txt', 'a')

prog = 0

while prog < durata:
    ser.write(b'\n')
    time.sleep(2.6)
    ser.write(b'LOOP 1\n')
    time.sleep(2.6)
    ts = dtt.now()
    risposta = ser.read(100)
    print(len(risposta))
    temperatura =  ((risposta[10] + (risposta[11]<<8))/10-32) * 5/9
    #temperatura = (temperatura/10 - 32) * 5/9
#trasforma farenheit in celsius
    pressione = (risposta[8] + (risposta[9]<<8))/1000 *  33.86389  
    umidità = risposta[12]
    print('Istante: ', ts, '; Temperatura: ', temperatura, ' °C ; Pressione: ', pressione, ' mBar; Umidità: ', umidità, '% \n')
    TS = np.append(TS, [ts])
    T = np.append(T, [temperatura])
    P = np.append(P, [pressione])
    U = np.append(U, [umidità])
    #print(TS, '\n', T, '\n', P, '\n', U, '\n')
    time.sleep(DeltaT-5.2)
    prog += DeltaT

Tab_WS['Tempo'] = TS
Tab_WS['Temperatura (°C)'] = T
Tab_WS['Pressione (mBar)'] = P
Tab_WS['Umidità (%)'] = U

print(Tab_WS)

fig, axs = plt.subplots(1, 3, figsize = (21, 7), sharey = False)
axs[0].plot(TS, T, marker='o', color = 'red')
axs[0].set(xlabel='Tempo')
axs[0].set(ylabel='Temperatura (°C)')
axs[0].grid()

axs[1].plot(TS, P, marker='o', color = 'green')
axs[1].set(xlabel='Tempo')
axs[1].set(ylabel='Pressione (mBar)')
axs[1].grid()

axs[2].plot(TS, U, marker='o', color = 'blue')
axs[2].set(xlabel='Tempo')
axs[2].set(ylabel='Umidità (%)')
axs[2].grid()

fig.suptitle('Temperatura, pressione ed umidità in funzione del tempo')
plt.savefig('./Grafici-CSV/GraficoProva.png')

name = input('Inserisci il nome del file dove salvare i dati: \n')

Tab_WS.to_csv(name+'.csv', index = False)

ser.close() 

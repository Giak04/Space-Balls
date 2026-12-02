import serial
import time
import datetime as dat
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
print(ser.name)


risposta = b''

ser.close()

'''
definisco degli array per immagazzinare i valori di temperatura, umidità,
pressione e tempo
'''

def interact(time):
    '''
    funzione che:
    - prende il timestamp dal pc
    - fa una misurazione ogni 30 s
    - restituisce dati di temperatura, pressione e umidità
    - mostra la lettura attuale su terminale
    - stampa dati su file csv

    time = tempo di presa dati, in minuti, è una variabile int
    '''

    ser = serial.Serial('/dev/ttyUSB0', 19200, serial.EIGHTBITS, serial.PARITY_NONE, serial.STOPBITS_ONE, 10 )

    '''
    definisco degli array per immagazzinare i valori di temperatura, umidità,
    pressione e tempo
    '''

    T = np.empty(0)
    H = np.empty(0)
    P = np.empty(0)
    tt = np.empty(0)


    f = open('dati.txt', 'a')

    #variabile che indica il numero di volte per le quali va reiterato
    #il ciclo for
    lun = time * 2

    for i in range (0, lun):
        ser.write(b'\n')
        time.sleep(2.6)
        ser.write(b'LOOP 1\n')
        time.sleep(2.6)
        risposta = ser.read(100)
        #prendiamo il tempo non appena riceviamo l'output della stazione
        t = dat.datetime.now()
        temperatura =  risposta[10] + (risposta[11]<<8)
        temperatura = (temperatura/10 - 32) * 5/9
        pressione = (risposta[8] + (risposta[9]<<8)))/1000 *  33.86389
        umidità = risposta[12]
        

        T = np.append(T, temperatura)
        H = np.append(H, umidità)
        P = np.append(P, pressione)
        tt = np.append(tt, t)
    
        f.write(str(risposta))
        time.sleep(24.8)

    f.close()

    #valore che serve per produrre una scala temporale che inizia a t = 0
    t_0 = tt[0]

    t = tt - t_0

    #manca la conversione in file csv
    #la pressione va convertita in bar
    ser.close()
    return t, T, H, P

time = 3

inter = interact(time)

t = inter[0]
T = inter[1]
H = inter[2]
P = inter[3]
#disegnamo i grafici di temperatura, umidità e pressione

plt.plot(t, T , color = 'red', label = 'Temperatura [T]')
plt.plot(t, H, color = 'blue', label = 'Umidità in percentuale')
plt.plot(t, P, color = 'green', label = 'pressione')
plt.title('Temperatura, umidità e pressione in funzione del tempo')
plt.xlabel('TEMPO [s]')
plt.legend(fontsize = 10, loc = 'best')
plt.show()

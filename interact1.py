import serial
import time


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


f = open('dati.txt', 'a')

for i in range (0, 1):
    ser.write(b'\n')
    time.sleep(2.6)
    ser.write(b'LOOP 1\n')
    time.sleep(2.6)
    risposta = ser.read(100)
    print(len(risposta))
    temperatura =  risposta[10] + (risposta[11]<<8)
    temperatura = (temperatura/10 - 32) * 5/9
    pressione = (risposta[8] + (risposta[9]<<8)))/1000 *  33.86389

    print( 'temperatura: ', temperatura, '°C')
    print('pressione: ', pressione, 'mBar')

    
    
    f.write(str(risposta))
    time.sleep(30)

f.close()


ser.close() 

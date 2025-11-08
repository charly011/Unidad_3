import serial
import time
def leer():
    lista = []
    n = 0
    while (True):
        if conexion.in_waiting > 0:
            datos = conexion.readline().strip()
            if datos != None:
                lista.append(datos)
                print(lista)
            n += 1
            if n>50:
                break
            time.sleep(0.1)

conexion = serial.Serial('COM3', 115200, timeout=1)
if __name__ == '__main__':
    leer()
    conexion.close()
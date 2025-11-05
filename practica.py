import serial
def leer():
    n = 0
    while (True):
        datos = conexion.readline().strip()
        if datos != None:
            print(datos)
        n += 1
        if n>10:
            break



conexion = serial.Serial('COM3', 115200, timeout=1)
if __name__ == "__main__":
    leer()
    conexion.close()
import cv2
import matplotlib.pyplot as plt
import numpy as np
import json
import serial
from collections import deque

puerto = serial.Serial("COM3",115200, timeout=1)

transmita = False
ancho = 800
alto = 600

valor1 = deque(maxlen=100)
valor2 = deque(maxlen=100)

plt.ioff()

fig, (x1,x2) = plt.subplots(2,1, figsize=(8,6))
fig.subplots_adjust(hspace=0.4)

x1.set_title("valor1")
x1.set_ylim(0, 100)
x1.set_xlim(0, 100)
x1.set_ylabel("Valores")
x1.grid(True)

x2.set_title("valor2")
x2.set_ylim(0, 100)
x2.set_xlim(0, 100)
x2.set_ylabel("Valores")
x2.grid(True)

linea1, = x1.plot([], [], color = 'red', linewidth = 2)
linea2, = x2.plot([], [], color = 'blue', linewidth = 2)

fondo = np.ones((alto, ancho, 3), dtype=np.uint8) * 255
texto = "Presiona 'i' para iniciar, con 'o' para detener, 'q' para salir"
cv2.putText(fondo, texto, (50, alto//2), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
cv2.imshow("Grafico", fondo)

while True:
    key = cv2.waitKey(1) & 0xFF
    if key == ord('i'):
        transmita = True
        puerto.write(b'1')
        
    elif key == ord('o'):
        transmita = False
        puerto.write(b'1')
        
    elif key == ord('q'):
        break
    
    if transmita and puerto.in_waiting:
        try:
            dato = puerto.readline().decode().strip()
            if not dato:
                continue
            datos = json.loads(dato)
            if not isinstance(datos,dict) or "values" not in datos:
                continue
            valores = datos.get("values", [])
            if not isinstance(valores,(list,tuple)) or len(valores) != 2:
                continue
            v1, v2 = valores
            valor1.append(v1)
            valor2.append(v2)
            linea1.set_data(range(len(valor1)), list(valor1))
            linea2.set_data(range(len(valor2)), list(valor2))
            fig.canvas.draw()
            img = np.array(fig.canvas.buffer_rgba())
            img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
            img = cv2.resize(img, (ancho, alto))
            
            cv2.imshow("Grafico", img)
        except Exception as e:
            print("Error",e)
            continue
    elif not transmita:
        cv2.imshow("Grafico", fondo)

cv2.destroyAllWindows()
puerto.close()
import cv2
import matplotlib.pyplot as plt
import numpy as np
import serial
import json

lista = []
puerto = serial.Serial("COM3",115200)

plt.ion()

while True:
    try:
        linea = puerto.readline().decode().strip()
        if not linea:
            continue
        objeto = json.loads(linea)
        print(objeto)
        valor = objeto["Values"]
        lista.append(valor)
        if len(lista) > 5:
            lista.pop(0)
        figura, ax = plt.subplots()
        #grafico = ax1.plot(lista, color='blue')
        #ax1.set_ylim(0, 400)
        grafico = ax.bar(range(len(lista)),lista)
        ax.set_ylim(0, 400)
        
        '''for graficos,lista in zip(graficos,lista):
            ax.text(graficos.get_x() + graficos.get_width() / 2, 
            lista + 1,
            str(lista), 
            ha='center', 
            va='bottom', 
            fontsize=10, 
            color='black')'''

        ax.set_xlabel('Sensor')
        ax.set_ylabel('Valores')
        ax.set_title('Grafico de barras con OpenCV')
        figura.canvas.draw()
        img = np.array(figura.canvas.buffer_rgba())
        img = cv2.cvtColor(img,cv2.COLOR_RGBA2BGR)
        cv2.imshow("Grafico de barras",img)
        cv2.waitKey(1)
        plt.close(figura)

        if cv2.waitKey(25) & 0xFF == ord('q'):
            break    
    except json.JSONDecodeError:
            print("Error al decodificar JSON")
    except Exception as e:
            print("Error inesperado:", e)
            break
puerto.close()
cv2.destroyAllWindows()
import cv2
import matplotlib.pyplot as plt
import numpy as np
import serial
import json

lista = []

puerto = serial.Serial('COM3', 115200)
plt.ion()

while True:
    try:
        datos = puerto.readline().decode().strip()
        if not datos:
            continue
        objeto = json.loads(datos)
        print(objeto)
        valor = objeto["values"]
        lista.append(valor)
        if len(lista) > 50:
            lista.pop(0)
        
        fig, ax = plt.subplots()
        grafico = ax.plot(lista)
        ax.set_ylim(0, 400)
        '''for grafico, ejery in zip(grafico, ejery):
            ax.text(grafico.get_x() + grafico.get_width() / 2, 
                    ejery + 1,
                    str(ejery),
                    ha='center',
                    va='bottom',
                    fontsize = 10,
                    color = 'black')'''

        ax.set(xlabel='Sensor', ylabel='Valores', title='Grafico Lineal')
        fig.canvas.draw()
        img = np.array(fig.canvas.renderer.buffer_rgba())
        img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        cv2.imshow('Grafico Lineal', img)
        cv2.waitKey(1)
        plt.close(fig)
        
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
        
    except json.JSONDecodeError:
        print("Error al decodificar el JSON")
        
    except Exception as e:
        print(f"Error: {e}")
        break
puerto.close()
cv2.destroyAllWindows()
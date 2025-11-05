import cv2
import matplotlib.pyplot as plt
import numpy as np
import serial
import json

puerto = serial.Serial('COM3', 115200, timeout=1)
plt.ion()

while True:
    try:
        datos = puerto.readline().decode().strip()
        if not datos:
            continue
        objeto = json.loads(datos)
        print(objeto)
        
        ejerx = objeto["labels"]
        ejery = objeto["values"]
        
        fig, ax = plt.subplots()
        grafico = ax.bar(ejerx,ejery, color = 'blue')
        
        for grafico, ejery in zip(grafico, ejery):
            ax.text(grafico.get_x() + grafico.get_width() / 2, 
                    ejery + 1,
                    str(ejery),
                    ha='center',
                    va='bottom',
                    fontsize = 10,
                    color = 'black')

        ax.set(xlabel='eje x ', ylabel='eje y', title='Grafico de barras con OpenCV')
        fig.canvas.draw()
        img = np.array(fig.canvas.renderer.buffer_rgba())
        img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        cv2.imshow('Grafico con OpenCV', img)
        cv2.waitKey(1)
        plt.close(fig)
        
        if cv2.waitKey(25) & 0xFF == ord('q'):
            puerto.close()
            break
        
    except json.JSONDecodeError:
        print("Error al decodificar el JSON")
        
    except Exception as e:
        print(f"Error: {e}")
        break
cv2.destroyAllWindows()
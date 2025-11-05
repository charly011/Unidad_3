import cv2
import matplotlib.pyplot as plt
import numpy as np
import serial
import json

'''#define pot2 33  
#define foto 34 
#define humedad 32 
#define TRIGGER_PIN 2  
#define ECHO_PIN 4  '''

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
        valor = objeto["values"]
        lista.append(valor)
        if len(lista) > 5:
            lista.pop(0)
        figura, graf = plt.subplots(2,2, figsize=(10,5))
        ax = graf[0][0]
        bx = graf[0][1]
        cx = graf[1][0]
        dx = graf[1][1]
        #grafico 1
        grafico = ax.bar(range(len(lista)),(lista))
        ax.set_ylim(0, 100)        

        for _graficos,_lista in zip(grafico,lista):#Este for es para poner los valores encima de las barras
            ax.text(_graficos.get_x() + _graficos.get_width() / 2, 
            _lista + 1,
            str(_lista), ha='center', 
            va='bottom', fontsize=10, color='black')
            
        #Grafico 2: Grafico de Pastel
        valorNuevo = 400 - valor
        bx.pie([valor,valorNuevo],labels=["Valor","valorNuevo"],
                autopct="%1.1f%%")
        bx.set_title("Grafico de Pastel con OpenCV")
        
        #grafico 3
        grafico = cx.bar(range(len(lista)),(lista))
        cx.set_ylim(0, 100)        

        for _graficos,_lista in zip(grafico,lista):#Este for es para poner los valores encima de las barras
            cx.text(_graficos.get_x() + _graficos.get_width() / 2, 
            _lista + 1,
            str(_lista), ha='center', 
            va='bottom', fontsize=10, color='black')
        
        #grafico 4
        valorNuevo = 400 - valor
        dx.pie([valor,valorNuevo],labels=["Valor","valorNuevo"],
                autopct="%1.1f%%")
        dx.set_title("Grafico de Pastel con OpenCV")
        
        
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
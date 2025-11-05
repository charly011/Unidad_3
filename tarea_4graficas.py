import cv2
import matplotlib.pyplot as plt
import numpy as np
import serial
import json

#listas para los datos de cada sensor
lista_pot2 = []
lista_foto = []
lista_ultrasonico = []
lista_humedad = []

puerto = serial.Serial("COM3", 115200)
plt.ion()

while True:
    try:
        linea = puerto.readline().decode().strip()
        if not linea:
            continue
            
        #verifica que la línea contenga los datos
        if not linea.startswith('{') or not linea.endswith('}'):
            print("Datos JSON inválidos:", linea)
            continue
            
        try:
            objeto = json.loads(linea)
        except json.JSONDecodeError as e:
            print(f"Error en el formato JSON: {e}")
            continue
            
        #optenemos todos los valores de los sensores
        for lectura in objeto["readings"]:
            if lectura["label"] == "Potenciómetro 2":
                valor1 = lectura["value"]
                lista_pot2.append(valor1)
            elif lectura["label"] == "Fotocelda":
                valor2 = lectura["value"]
                lista_foto.append(valor2)
            elif lectura["label"] == "Sensor Ultrasónico":
                valor3 = lectura["value"]
                lista_ultrasonico.append(valor3)
            elif lectura["label"] == "Humedad Suelo":
                valor4 = lectura["value"]
                lista_humedad.append(valor4)
        
        #que solo sean vean 5 datos y elimine el mas viejo 
        if len(lista_pot2) > 5:
            lista_pot2.pop(0)
        if len(lista_foto) > 5:
            lista_foto.pop(0)
        if len(lista_ultrasonico) > 5:
            lista_ultrasonico.pop(0)
        if len(lista_humedad) > 5:
            lista_humedad.pop(0)
        
        #crear la figura con 4 subplots
        figura, graf = plt.subplots(2,2, figsize=(12,8))
        
        #gráfica de barras - potenciómetro 
        grafico = graf[0,0].bar(range(len(lista_pot2)), lista_pot2)
        graf[0,0].set_ylim(0, 100)
        graf[0,0].set_title("Potenciómetro 2")
        for _graficos,_lista in zip(grafico,lista_pot2):
            graf[0,0].text(_graficos.get_x() + _graficos.get_width() / 2,
                         _lista + 1,
                         str(_lista), ha='center',
                         va='bottom', fontsize=10, color='black')
        
        #gráfica de pastel - sensor ultrasónico
        valor_ultrasonico = lista_ultrasonico[-1] if lista_ultrasonico else 0
        #limite del valor a 4 metros
        valor_ultrasonico = min(valor_ultrasonico, 400)
        valor_restante = 400 - valor_ultrasonico
        graf[0,1].pie([valor_ultrasonico, valor_restante],
                     labels=["Ultrasónico", "Restante"],
                     autopct="%1.1f%%")
        graf[0,1].set_title("Sensor Ultrasónico")
        
        #gráfico de líneas - fotocelda
        graf[1,0].plot(range(len(lista_foto)), lista_foto, 'b-', marker='o')
        graf[1,0].set_ylim(0, 100)
        graf[1,0].set_title("Fotocelda")
        graf[1,0].grid(True)
        
        #gráfico de puntos - sensor de suelo
        graf[1,1].scatter(range(len(lista_humedad)), lista_humedad, c='red')
        graf[1,1].set_ylim(0, -200)
        graf[1,1].set_title("Humedad Suelo")
        graf[1,1].grid(True)
        
        figura.canvas.draw()
        img = np.array(figura.canvas.buffer_rgba())
        img = cv2.cvtColor(img, cv2.COLOR_RGBA2BGR)
        cv2.imshow("Gráficos de Sensores", img)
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
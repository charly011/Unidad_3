import cv2
import serial
import numpy as np
import matplotlib.pyplot as plt

puerto = serial.Serial("COM4", 115200, timeout=1)
lista = []
plt.ion()

while True:
    valor = puerto.readline().decode().strip()
    if not valor:
        continue

    valor = int(valor)

    lista.append(valor)
    if len(lista) > 10:
        lista.pop(0)


    figura, (gr_lineas, gr_barras) = plt.subplots(2, 1, figsize=(10, 5))
    figura.subplots_adjust(hspace=0.4)

    # Grafico de lineas
    gr_lineas.plot(range(len(lista)), lista, marker='o', color="#A2E218", linewidth=2)
    gr_lineas.set_ylabel('Valores')
    gr_lineas.set_title('Gráfico de Líneas')
    gr_lineas.set_ylim(0,100)
    gr_lineas.set_xlim(0,9)
    gr_lineas.grid(True)
    
    # Grafico de barras
    grafico = gr_barras.bar(range(len(lista)), lista, color="#1BC3CC")
    gr_barras.set_xlabel('Sensor')
    gr_barras.set_ylabel('Valores')
    gr_barras.set_ylim(0,100)
    gr_barras.set_xlim(0,9)
    gr_barras.set_title('Gráfico de Barras con OpenCV')
    gr_barras.grid(True)


    for barra, valor_barra in zip(grafico, lista):
        gr_barras.text(
            barra.get_x() + barra.get_width() / 2,
            valor_barra + 1,  
            f"{valor_barra:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
            color="black"
        )


    figura.canvas.draw()
    imagen = np.array(figura.canvas.buffer_rgba())
    imagen = cv2.cvtColor(imagen, cv2.COLOR_RGBA2BGRA)


    cv2.imshow("Valores desde ESPMane", imagen)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break
    plt.close(figura)

puerto.close()
cv2.destroyAllWindows()
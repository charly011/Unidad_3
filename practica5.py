import cv2
import matplotlib.pyplot as plt
import numpy as np
import random

#grafica de barras
ejerx = ['A','B','C','D']
ejery = []
for i in range(1,5):
    ejery.append(random.randint(1,100))
    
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
cv2.waitKey(0)
cv2.destroyAllWindows()
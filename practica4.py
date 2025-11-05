import cv2
import matplotlib.pyplot as plt
import numpy as np
import random

#print('hola mundo')

l1 = []
l2 = []
for i in range(1,5):
    l1.append(random.randint(1,100))
    l2.append(random.randint(1,100))
    
fig, ax = plt.subplots()
ax.plot(l1, l2)
ax.set(xlabel='x label', ylabel='y label', title='Grafica')
fig.canvas.draw()
img = np.array(fig.canvas.renderer.buffer_rgba())
img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
cv2.imshow('Grafico', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
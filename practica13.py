import cv2
import serial
import numpy as np

puerto = serial.Serial("COM3",115200)
ancho, alto = 800, 600
fondo = np.ones((alto, ancho, 3), dtype=np.uint8) * 255

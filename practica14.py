import cv2
import serial
import numpy as np
import matplotlib.pyplot as plt
import socket

ipESP32 = "192.168.101.9"
puerto_servidor = 8888

servidor = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
servidor.connect((ipESP32,puerto_servidor))

lista = []

while True:
    
    try:
        dato = servidor.recv(1024).decode("utf-8").strip()
    
        if not dato:
            continue
    
        print(dato)
        lista.append(dato)
        
        if len(lista) >= 10:
            break
        
    except Exception as e:
        print(f"Error: {e}")

servidor.close()
import tkinter as tk
from tkinter import messagebox
import serial
import time

class principal():
    def __init__(self):  
        self.root = tk.Tk()
        self.root.title("Practica 2")
        self.root.geometry("400x300")
        self.conexion = None

    def inicio(self):
        self.mensaje = tk.Label(self.root, text="Bienvenido a la ESP32")
        self.mensaje.place(x=10, y=10)
        self.boton = tk.Button(self.root, text="Mostrar Mensaje", command=self.mostrar_mensaje)
        self.boton.place(x=10, y=50)
        self.root.mainloop()
        if self.conexion:
            self.conexion.close()

    def mostrar_mensaje(self):
        try:
            self.conexion = serial.Serial('COM3', 115200, timeout=1)
            self.n = 0
            while True:
                data = self.conexion.readline().rstrip()
                if data != b'':
                    self.mensaje.config(text=f"{data.decode('utf-8')}")
                    self.root.update_idletasks()
                self.n += 1
                if self.n > 10:
                    self.conexion.close()
                    break
                time.sleep(0.1)
        except serial.SerialException as e:
            messagebox.showerror("Error", f"No se pudo conectar al puerto serie: {e}")

if __name__ == "__main__":  # <- corregido
    app = principal()
    app.inicio()

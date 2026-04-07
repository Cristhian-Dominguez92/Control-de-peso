import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame
import os

# 1. INICIALIZACIÓN ROBUSTA DE AUDIO
# Configuramos el mixer antes de iniciarlo para evitar retrasos o falta de sonido
pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.mixer.init()

# 2. CONFIGURACIÓN DE LA VENTANA
root = tk.Tk()
root.title("Control de Peso")
root.geometry("450x550")

# --- VARIABLES GLOBALES Y RUTAS ---
# Usa r"" para que Windows no confunda las carpetas con comandos de texto
RUTA_MUSICA = r"D:\programas python\control de peso\12  ARROCHAFUNK PEGA ESSA CACHORRA  DJ Lorran Áudio - taangapy.mp3"
# --- FUNCIONES ---

def rotar_imagen():
    try:
        if hasattr(verificar_peso, 'img_original'):
            verificar_peso.angulo = (verificar_peso.angulo + 10) % 360
            img_rotada = verificar_peso.img_original.rotate(verificar_peso.angulo)
            img_tk = ImageTk.PhotoImage(img_rotada)
            label_img.config(image=img_tk)
            label_img.image = img_tk
            # Sigue rotando mientras la ventana exista
            root.after(100, rotar_imagen)
    except Exception:
        pass # Evita errores al cerrar la ventana

def reproducir_musica():
    try:
        if os.path.exists(RUTA_MUSICA):
            pygame.mixer.music.load(RUTA_MUSICA)
            pygame.mixer.music.set_volume(1.0) # Volumen al máximo
            pygame.mixer.music.play(-1) # El -1 hace que la música se repita
        else:
            print("Error: El archivo de música no se encuentra en la ruta.")
            label_mensaje.config(text="Archivo de audio no encontrado")
    except Exception as e:
        print(f"Error de Pygame: {e}")

def verificar_peso():
    try:
        valor_entrada = entry_peso.get()
        if not valor_entrada:
            return
            
        peso = float(valor_entrada)
        
        # Lógica de peso
        if peso > 100 or peso < 60:
            if peso > 100:
                label_mensaje.config(text="¡PROHIBIDO GORDAS!", fg="red")
                img_nombre = "advertencia.jpg.jpg" # Ajustado a tu nombre de archivo
            else:
                label_mensaje.config(text="¡ESTÁS DESAPARECIENDO!", fg="blue")
                img_nombre = "prohibido.jpg"

            # Cargar imagen y empezar rotación
            try:
                img = Image.open(img_nombre)
                img = img.resize((200, 200))
                verificar_peso.img_original = img
                verificar_peso.angulo = 0
                rotar_imagen()
            except Exception as e:
                print(f"Error imagen: {e}")

            # Lanzar música si no está sonando ya
            if not pygame.mixer.music.get_busy():
                reproducir_musica()
                
        else:
            # Peso aceptable: Detener todo
            messagebox.showinfo("Peso Aceptable", "Tu peso está dentro del rango aceptable.")
            label_img.config(image="")
            label_mensaje.config(text="ESTAS HECHO UN BOMBOM", fg="green")
            pygame.mixer.music.stop()
            if hasattr(verificar_peso, 'img_original'):
                del verificar_peso.img_original

    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número válido.")

# --- WIDGETS DE LA INTERFAZ ---

tk.Label(root, text="CONTROL DE ACCESO POR PESO", font=("Arial", 12, "bold")).pack(pady=10)

label_peso = tk.Label(root, text="Ingresa tu peso (kg):")
label_peso.pack()

entry_peso = tk.Entry(root, font=("Arial", 12), justify="center")
entry_peso.pack(pady=5)

button_verificar = tk.Button(root, text="VERIFICAR", command=verificar_peso, 
                             bg="orange", font=("Arial", 10, "bold"), width=20)
button_verificar.pack(pady=15)

label_mensaje = tk.Label(root, text="", font=("Arial", 14, "bold"))
label_mensaje.pack(pady=10)

label_img = tk.Label(root)
label_img.pack(pady=10)

# ÚNICO mainloop al final del archivo
root.mainloop()
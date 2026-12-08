import tkinter as tk
from PIL import Image, ImageTk
import sys
import os

# ---------------- RUTAS SEGURAS PARA IMÁGENES ----------------
BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))

def ruta_archivo(nombre):
    return os.path.join(BASE_DIR, nombre)

# ---------------- FUNCIONES ----------------

def scan1(event):
    entry1.config(state="disabled")
    entry2.focus()

def scan2(event):
    entry2.config(state="disabled")
    entry3.focus()

def scan3(event):
    entry3.config(state="disabled")
    verificar()

def verificar():
    c1 = entry1.get()
    c2 = entry2.get()
    c3 = entry3.get()

    # Mostrar overlay temporal
    overlay.place(relwidth=1, relheight=1)

    if c1 == c2 == c3:
        overlay.configure(bg="#2ecc71")  # verde
        resultado.config(text="CONTENEDOR CORRECTO", fg="white", bg="#2ecc71")
        icono_ok.place(relx=0.5, rely=0.6, anchor="center")
        icono_error.place_forget()
    else:
        overlay.configure(bg="#e74c3c")  # rojo
        resultado.config(text="ERROR CONTENEDOR / ETIQUETA", fg="white", bg="#e74c3c")
        icono_error.place(relx=0.5, rely=0.6, anchor="center")
        icono_ok.place_forget()

    # Después de 5 segundos, reiniciar
    ventana.after(5000, reiniciar)

def reiniciar():
    overlay.place_forget()
    icono_ok.place_forget()
    icono_error.place_forget()

    resultado.config(text="", bg="#3498db")

    entry1.config(state="normal")
    entry2.config(state="normal")
    entry3.config(state="normal")

    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    entry3.delete(0, tk.END)

    entry1.focus()

def salir():
    root.destroy()

# ---------------- VENTANA ----------------

root = tk.Tk()
root.withdraw()

ventana = tk.Toplevel(root)
ventana.geometry("1920x1080")
ventana.resizable(False, False)
ventana.overrideredirect(True)

# ---------------- IMAGEN DE FONDO ----------------

fondo_img = Image.open(ruta_archivo("fondo.jpg")).resize((1920,1080))
fondo = ImageTk.PhotoImage(fondo_img)
bg_label = tk.Label(ventana, image=fondo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ---------------- OVERLAY ----------------

overlay = tk.Frame(ventana, bg="#3498db")
overlay.place_forget()

# ---------------- LOGO ----------------

logo_img = Image.open(ruta_archivo("logo.png")).resize((250,150))
logo = ImageTk.PhotoImage(logo_img)
logo_label = tk.Label(ventana, image=logo, bg="#3498db")
logo_label.pack(pady=10)

# ---------------- TITULO ----------------

titulo = tk.Label(ventana, text="VERIFICACIÓN DE CONTENEDOR", font=("Arial",28,"bold"), fg="white", bg="#3498db")
titulo.pack(pady=10)

# ---------------- ICONOS ----------------

img_ok = ImageTk.PhotoImage(Image.open(ruta_archivo("ok.png")).resize((200,200)))
img_error = ImageTk.PhotoImage(Image.open(ruta_archivo("error.png")).resize((200,200)))
icono_ok = tk.Label(ventana, bg="#2ecc71", image=img_ok)
icono_error = tk.Label(ventana, bg="#e74c3c", image=img_error)

# ---------------- CAMPOS ----------------

frame = tk.Frame(ventana, bg="#3498db")
frame.pack(pady=40)

label1 = tk.Label(frame,text="Escanea el código QR 1:",font=("Arial",18),bg="#3498db",fg="white")
label1.grid(row=0,column=0,padx=20,pady=20)
entry1 = tk.Entry(frame,font=("Arial",18),justify="center",width=30)
entry1.grid(row=0,column=1,padx=20)

label2 = tk.Label(frame,text="Escanea el código QR 2:",font=("Arial",18),bg="#3498db",fg="white")
label2.grid(row=1,column=0,padx=20,pady=20)
entry2 = tk.Entry(frame,font=("Arial",18),justify="center",width=30)
entry2.grid(row=1,column=1,padx=20)

label3 = tk.Label(frame,text="Escanea el código QR 3:",font=("Arial",18),bg="#3498db",fg="white")
label3.grid(row=2,column=0,padx=20,pady=20)
entry3 = tk.Entry(frame,font=("Arial",18),justify="center",width=30)
entry3.grid(row=2,column=1,padx=20)

# ---------------- RESULTADO ----------------

resultado = tk.Label(ventana, text="", font=("Arial",36,"bold"), bg="#3498db", fg="white")
resultado.pack(pady=180)

# ---------------- BOTON SALIR ----------------

btn_salir = tk.Button(ventana, text="SALIR", font=("Arial",18,"bold"), bg="red", fg="white", command=salir, width=10)
btn_salir.place(x=1750,y=20)

# ---------------- EVENTOS ----------------

entry1.bind("<Return>", scan1)
entry2.bind("<Return>", scan2)
entry3.bind("<Return>", scan3)

entry1.focus()
ventana.mainloop()
import tkinter as tk
import random

ventana = tk.Tk()
ventana.title("Un para la mujer mas hermosa Valeria")
ventana.geometry("550x650")
ventana.configure(bg="#ddecff")
ventana.resizable(False, False)

# Fondo y decoración
titulo = tk.Label(
    ventana,
    text="🌷 Mi felicidad: Valeria 🌷",
    font=("Georgia", 25, "bold"),
    bg="#ddecff",
    fg="#24558a"
)
titulo.pack(pady=35)

nombre = tk.Label(
    ventana,
    text="Para Valeria 💙",
    font=("Georgia", 20, "italic"),
    bg="#ddecff",
    fg="#497eae"
)
nombre.pack(pady=10)

flores = tk.Label(
    ventana,
    text="🌷  🌷  🌷  🌷  🌷",
    font=("Arial", 35),
    bg="#ddecff"
)
flores.pack(pady=25)

mensaje = tk.Label(
    ventana,
    text="Hay días que son dificiles,\n"
         "pero luego llega,\n"
         "un momento de tranquilidad\n"
         "y algo bonito que nos haga sonreír.",
    font=("Georgia", 15),
    bg="#ddecff",
    fg="#315d85",
    justify="center"
)
mensaje.pack(pady=30)

def cambiar_mensaje():
    textos = [
        "Eres como un jardín Valeria:\n"
        "en donde encuentro mi paz, tranquilidad y felicidad\n"
        "para que mi día cambien por completo. 🌷",

        "Los días buenos y malos existen,\n"
        "pero tu siempre sales adelante como una gran mujer,\n"
        "sonriendo y haciendo todo perfecto. ☁️",

        "Porque con una sonrisa en tu carita,\n"
        "porque con un brillo en tus ojitos,\n"
        "logras cautivarme de la forma mas bonita. 💙",

        "Eres la mejor en todo\n"
        "de pies a cabeza,\n"
        "por dentro y por fuera, \n"
        "y yo, completamente enamorado de ti. 🦋",

        "Desde este medio me rindo ante ti,\n"
        "Fabian te extraña cada minuto, segundo y dia,\n"
        "pero vives en mi corazon y en mi mente, te quiero mucho. 🌷"
    ]

    mensaje.config(text=random.choice(textos))

boton = tk.Button(
    ventana,
    text="Hermosa, unica y perfecta ✨",
    command=cambiar_mensaje,
    font=("Georgia", 12),
    bg="#649bd0",
    fg="white",
    activebackground="#3979b8",
    relief="flat",
    padx=20,
    pady=12,
    cursor="hand2"
)
boton.pack(pady=30)

despedida = tk.Label(
    ventana,
    text="Hecho para la mejor psicologa Valeria 💙",
    font=("Georgia", 12, "italic"),
    bg="#ddecff",
    fg="#497eae"
)
despedida.pack(side="bottom", pady=35)

ventana.mainloop()
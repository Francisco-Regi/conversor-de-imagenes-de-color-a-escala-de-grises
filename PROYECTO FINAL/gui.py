import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from image_processor import CL_MODELO

class CL_VISTA:
    def __init__(self, root):
        self.root = root
        self.root.title("Procesador de Imágenes")
        self.root.geometry("1200x600")

        self.MODELO = CL_MODELO()

        self.etiqueta_original = tk.Label(self.root, text="Original")
        self.etiqueta_original.grid(row=1, column=0, padx=10, pady=10)

        self.etiqueta_procesada = tk.Label(self.root, text="Procesada")
        self.etiqueta_procesada.grid(row=1, column=1, padx=10, pady=10)

        self.etiqueta_imagen_original = tk.Label(self.root)
        self.etiqueta_imagen_original.grid(row=2, column=0, padx=10, pady=10)

        self.etiqueta_imagen_procesada = tk.Label(self.root)
        self.etiqueta_imagen_procesada.grid(row=2, column=1, padx=10, pady=10)

        self.boton_cargar = tk.Button(self.root, text="Cargar Imagen", command=self.cargar_imagen)
        self.boton_cargar.grid(row=0, column=0, columnspan=2, pady=10)

        self.boton_ruido_rosa = tk.Button(self.root, text="Agregar Ruido Rosa", command=self.agregar_ruido_rosa)
        self.boton_ruido_rosa.grid(row=0, column=2, padx=10, pady=10)

        self.boton_ruido_blanco = tk.Button(self.root, text="Agregar Ruido Blanco", command=self.agregar_ruido_blanco)
        self.boton_ruido_blanco.grid(row=0, column=3, padx=10, pady=10)

        self.boton_ruido_impacto = tk.Button(self.root, text="Agregar Ruido de Impacto", command=self.agregar_ruido_impacto)
        self.boton_ruido_impacto.grid(row=0, column=4, padx=10, pady=10)

        #self.boton_eliminar_ruido = tk.Button(self.root, text="Eliminar Ruido", command=self.eliminar_ruido)
        #self.boton_eliminar_ruido.grid(row=0, column=5, padx=10, pady=10)

        self.boton_detectar_bordes = tk.Button(self.root, text="Detectar Bordes", command=self.detectar_bordes)
        self.boton_detectar_bordes.grid(row=0, column=6, padx=10, pady=10)

        self.etiqueta_tipo_imagen_procesada = tk.Label(self.root)
        self.etiqueta_tipo_imagen_procesada.grid(row=3, column=0, columnspan=7, pady=10)

        # Botones para eliminar ruido
        self.boton_eliminar_ruido_rosa = tk.Button(self.root, text="Eliminar Ruido Rosa", command=self.eliminar_ruido_rosa)
        self.boton_eliminar_ruido_rosa.grid(row=4, column=2, padx=10, pady=10)
        self.boton_eliminar_ruido_blanco = tk.Button(self.root, text="Eliminar Ruido Blanco", command=self.eliminar_ruido_blanco)
        self.boton_eliminar_ruido_blanco.grid(row=4, column=3, padx=10, pady=10)
        self.boton_eliminar_ruido_impacto = tk.Button(self.root, text="Eliminar Ruido de Impacto", command=self.eliminar_ruido_impacto)
        self.boton_eliminar_ruido_impacto.grid(row=4, column=4, padx=10, pady=10)

        self.ruido_aplicado = []

        # desabilita los botones si ay un ruido aplicado
        self.actualizar_estado_botones()

    def cargar_imagen(self):
        ruta_archivo = filedialog.askopenfilename()
        if ruta_archivo:
            self.MODELO.cargar_imagen(ruta_archivo)
            self.actualizar_imagenes()

    def agregar_ruido_rosa(self):
        self.MODELO.agregar_ruido_rosa()
        self.ruido_aplicado.append("Rosa")
        self.actualizar_imagenes()
        self.actualizar_estado_botones()
        self.etiqueta_tipo_imagen_procesada.config(text="Ruido Rosa aplicado")

    def agregar_ruido_blanco(self):
        self.MODELO.agregar_ruido_blanco()
        self.ruido_aplicado.append("Blanco")
        self.actualizar_imagenes()
        self.actualizar_estado_botones()
        self.etiqueta_tipo_imagen_procesada.config(text="Ruido Blanco aplicado")

    def agregar_ruido_impacto(self):
        self.MODELO.agregar_ruido_impacto()
        self.ruido_aplicado.append("Impacto")
        self.actualizar_imagenes()
        self.actualizar_estado_botones()
        self.etiqueta_tipo_imagen_procesada.config(text="Ruido de Impacto aplicado")

    #def eliminar_ruido(self):
     #   self.MODELO.eliminar_ruido()
     #   self.ruido_aplicado.clear()  # Limpiar la lista de ruido aplicado
     #   self.actualizar_imagenes()
     #   self.actualizar_estado_botones()
     #   self.etiqueta_tipo_imagen_procesada.config(text="Ruido eliminado")

    def detectar_bordes(self):
        self.MODELO.detectar_bordes()
        self.actualizar_imagenes()
        self.etiqueta_tipo_imagen_procesada.config(text="Bordes detectados")

    def eliminar_ruido_rosa(self):
        self.MODELO.eliminar_ruido_rosa()
        self.ruido_aplicado.remove("Rosa")
        self.actualizar_imagenes()
        self.actualizar_estado_botones()

    def eliminar_ruido_blanco(self):
        self.MODELO.eliminar_ruido_blanco()
        self.ruido_aplicado.remove("Blanco")
        self.actualizar_imagenes()
        self.actualizar_estado_botones()

    def eliminar_ruido_impacto(self):
        self.MODELO.eliminar_ruido_impacto()
        self.ruido_aplicado.remove("Impacto")
        self.actualizar_imagenes()
        self.actualizar_estado_botones()

    def actualizar_imagenes(self):
        if self.MODELO.imagen_original is not None:
            imagen_original = cv2.cvtColor(self.MODELO.imagen_original, cv2.COLOR_BGR2RGB)
            imagen_original = Image.fromarray(imagen_original)
            imagen_original.thumbnail((350, 350))
            imagen_original = ImageTk.PhotoImage(imagen_original)
            self.etiqueta_imagen_original.config(image=imagen_original)
            self.etiqueta_imagen_original.image = imagen_original

        if self.MODELO.imagen_procesada is not None:
            imagen_procesada = self.MODELO.imagen_procesada
            imagen_procesada = Image.fromarray(imagen_procesada)
            imagen_procesada.thumbnail((350, 350))
            imagen_procesada = ImageTk.PhotoImage(imagen_procesada)
            self.etiqueta_imagen_procesada.config(image=imagen_procesada)
            self.etiqueta_imagen_procesada.image = imagen_procesada

    def actualizar_estado_botones(self):
        if self.ruido_aplicado:
            # Si hay ruido aplicado, deshabilitar los botones de agregar ruido
            self.boton_ruido_rosa.config(state=tk.DISABLED)
            self.boton_ruido_blanco.config(state=tk.DISABLED)
            self.boton_ruido_impacto.config(state=tk.DISABLED)
            # Habilitar el boton del ruido aplicado
            self.boton_eliminar_ruido_rosa.config(state=tk.NORMAL if "Rosa" in self.ruido_aplicado else tk.DISABLED)
            self.boton_eliminar_ruido_blanco.config(state=tk.NORMAL if "Blanco" in self.ruido_aplicado else tk.DISABLED)
            self.boton_eliminar_ruido_impacto.config(state=tk.NORMAL if "Impacto" in self.ruido_aplicado else tk.DISABLED)
        else:
            # Si no hay ruido de inabilida los botones de eliminar ruido
            self.boton_ruido_rosa.config(state=tk.NORMAL)
            self.boton_ruido_blanco.config(state=tk.NORMAL)
            self.boton_ruido_impacto.config(state=tk.NORMAL)
            self.boton_eliminar_ruido_rosa.config(state=tk.DISABLED)
            self.boton_eliminar_ruido_blanco.config(state=tk.DISABLED)
            self.boton_eliminar_ruido_impacto.config(state=tk.DISABLED)
#metodo principal para le ejecucion del programa
if __name__ == "__main__":
    root = tk.Tk()
    app = CL_VISTA(root)
    root.mainloop()

import tkinter as tk
from tkinter import filedialog
from PIL import ImageTk
from modelo import Modelo

class Vista:
    def __init__(self, root):
        self.root = root

        self.label = tk.Label(root, text="Seleccione una imagen para su alisis:")
        self.label.pack()

        self.boton_seleccionar = tk.Button(root, text="Seleccionar Imagen", command=self.seleccionar_imagen)
        self.boton_seleccionar.pack()

        self.label_info_pixel = tk.Label(root, text="")
        self.label_info_pixel.pack()

        self.canvas = tk.Canvas(root)
        self.canvas.pack()

    def seleccionar_imagen(self):
        ruta_imagen = filedialog.askopenfilename(filetypes=[("Archivos de imagen", "*.jpg;*.jpeg;*.png")])
        if ruta_imagen:
            self.imagen_color, self.valores_pixeles = Modelo.convertir_a_color(ruta_imagen)
            self.mostrar_imagen_color(self.imagen_color)

    def mostrar_imagen_color(self, imagen_color):
        self.imagen_tk = ImageTk.PhotoImage(imagen_color)
        self.canvas.config(width=self.imagen_tk.width(), height=self.imagen_tk.height())
        self.canvas.create_image(0, 0, anchor="nw", image=self.imagen_tk)

        self.canvas.bind("<Motion>", self.actualizar_info_pixel)

    def actualizar_info_pixel(self, event):
        x, y = event.x, event.y
        if 0 <= x < self.imagen_tk.width() and 0 <= y < self.imagen_tk.height():
            valor_pixel = self.valores_pixeles[y][x]
            self.label_info_pixel.config(text=f"Coordenadas: ({x}, {y}) - Valor: {valor_pixel}")

def main():
    root = tk.Tk()
    vista = Vista(root)
    root.mainloop()

if __name__ == "__main__":
    main()

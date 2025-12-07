import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from image_processor import ImageProcessor 

class ImageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Procesador de imagen agregado y eliminacion de ruido")
        self.root.geometry("800x400")

        self.image_processor = ImageProcessor()

        self.original_label = tk.Label(self.root)
        self.original_label.grid(row=0, column=0, padx=10, pady=10)

        self.processed_label = tk.Label(self.root)
        self.processed_label.grid(row=0, column=1, padx=10, pady=10)

        self.load_button = tk.Button(self.root, text="Cargar Imagen", command=self.load_image)
        self.load_button.grid(row=1, column=0, columnspan=2, pady=10)

        self.denoise_button = tk.Button(self.root, text="Agregar Ruido", command=self.denoise_image)
        self.denoise_button.grid(row=2, column=0, pady=10)

        self.enhance_button = tk.Button(self.root, text="Eliminar Ruido", command=self.enhance_image)
        self.enhance_button.grid(row=2, column=1, pady=10)

        self.edges_button = tk.Button(self.root, text="Detectar Bordes", command=self.detect_edges)
        self.edges_button.grid(row=3, column=0, pady=10)

    def load_image(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.image_processor.load_image(file_path)
            self.update_images()

    def denoise_image(self):
        self.image_processor.denoise()
        self.update_images()

    def enhance_image(self):
        self.image_processor.enhance_contrast()
        self.update_images()

    def detect_edges(self):
        self.image_processor.detect_edges()
        self.update_images()

    def update_images(self):
        if self.image_processor.original_image is not None:
            original_image = cv2.cvtColor(self.image_processor.original_image, cv2.COLOR_BGR2RGB)
            original_image = Image.fromarray(original_image)
            original_image = ImageTk.PhotoImage(original_image)
            self.original_label.config(image=original_image)
            self.original_label.image = original_image

        if self.image_processor.processed_image is not None:
            processed_image = cv2.cvtColor(self.image_processor.processed_image, cv2.COLOR_BGR2RGB)
            processed_image = Image.fromarray(processed_image)
            processed_image = ImageTk.PhotoImage(processed_image)
            self.processed_label.config(image=processed_image)
            self.processed_label.image = processed_image

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageApp(root)
    root.mainloop()

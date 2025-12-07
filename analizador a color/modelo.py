from PIL import Image

class Modelo:
    @staticmethod
    def convertir_a_color(ruta_imagen):
        imagen = Image.open(ruta_imagen)
        imagen_color = imagen.convert("RGB")  # Convertir a color
        valores_pixeles = list(imagen_color.getdata())  # Obtener valores de píxeles
        ancho, alto = imagen_color.size
        valores_pixeles = [valores_pixeles[i * ancho:(i + 1) * ancho] for i in range(alto)]  # Organizar en filas
        return imagen_color, valores_pixeles


#tres valores decimales 0-255 
    
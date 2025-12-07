from PIL import Image

class Modelo:
    @staticmethod
    def convertir_a_binario(ruta_imagen):
        imagen = Image.open(ruta_imagen)
        imagen_bn = imagen.convert("L")  # Convertir a escala de grises
        valores_pixeles = list(imagen_bn.getdata())  # Obtener valores de píxeles
        ancho, alto = imagen_bn.size
        valores_pixeles = [valores_pixeles[i * ancho:(i + 1) * ancho] for i in range(alto)]  # Organizar en filas
        return imagen_bn, valores_pixeles


#tres valores decimales 0-255 
    
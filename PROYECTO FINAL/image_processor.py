import cv2
import numpy as np

class CL_MODELO:
    def __init__(self):
        self.imagen_original = None
        self.imagen_procesada = None
        self.ruido_rosa_agregado = False
        self.ruido_blanco_agregado = False
        self.ruido_impacto_agregado = False
    #CARGA LA IMAGEN Y HACE UNA COPIA PARA MOSTRAR Y APLICAR LOS RUIDOS    
    def cargar_imagen(self, ruta_archivo):
        self.imagen_original = cv2.imread(ruta_archivo)
        self.imagen_procesada = self.imagen_original.copy()
        self.ruido_rosa_agregado = False
        self.ruido_blanco_agregado = False
        self.ruido_impacto_agregado = False

    def agregar_ruido_rosa(self):
        ruido_rosa = np.random.poisson(self.imagen_procesada / 255.0 * 0.5)
        self.imagen_procesada = np.clip((ruido_rosa * 255.0 / 0.5).astype(np.uint8), 0, 255)
        self.ruido_rosa_agregado = True

    def agregar_ruido_blanco(self):
        ruido_blanco = np.random.normal(scale=25, size=self.imagen_procesada.shape)
        self.imagen_procesada = np.clip(self.imagen_procesada + ruido_blanco, 0, 255).astype(np.uint8)
        self.ruido_blanco_agregado = True

    def agregar_ruido_impacto(self):
        ruido_impacto = np.random.randint(0, 256, size=self.imagen_procesada.shape, dtype=np.uint8)
        self.imagen_procesada = cv2.addWeighted(self.imagen_procesada, 0.5, ruido_impacto, 0.5, 0)
        self.ruido_impacto_agregado = True

    def eliminar_ruido(self):
        self.imagen_procesada = self.imagen_original.copy()
        self.ruido_rosa_agregado = False
        self.ruido_blanco_agregado = False
        self.ruido_impacto_agregado = False

    def eliminar_ruido_rosa(self):
        if self.ruido_rosa_agregado:
            self.eliminar_ruido()

    def eliminar_ruido_blanco(self):
        if self.ruido_blanco_agregado:
            self.eliminar_ruido()

    def eliminar_ruido_impacto(self):
        if self.ruido_impacto_agregado:
            self.eliminar_ruido()

    def mejorar_contraste(self):
        self.imagen_procesada = cv2.equalizeHist(cv2.cvtColor(self.imagen_procesada, cv2.COLOR_BGR2GRAY))

    def detectar_bordes(self):
        self.imagen_procesada = cv2.Canny(cv2.cvtColor(self.imagen_procesada, cv2.COLOR_BGR2GRAY), 100, 200)

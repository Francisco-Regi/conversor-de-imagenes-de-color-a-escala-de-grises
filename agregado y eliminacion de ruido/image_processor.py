import cv2
import numpy as np

class ImageProcessor:
    def __init__(self):
        self.original_image = None
        self.processed_image = None

    def load_image(self, file_path):
        self.original_image = cv2.imread(file_path)
        self.processed_image = self.original_image.copy()

    def denoise(self):
        self.processed_image = cv2.fastNlMeansDenoisingColored(self.processed_image, None, 10, 10, 7, 21)

    def enhance_contrast(self):
        self.processed_image = cv2.equalizeHist(cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2GRAY))

    def detect_edges(self):
        self.processed_image = cv2.Canny(cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2GRAY), 100, 200)

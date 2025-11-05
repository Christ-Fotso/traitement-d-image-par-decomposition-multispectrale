# segmentation.py
from PIL import Image
import numpy as np
from skimage import color, filters
from skimage.segmentation import slic, mark_boundaries
from skimage.color import label2rgb

class Segmentation:
    @staticmethod
    def seuillage(image):
        gray = color.rgb2gray(np.array(image))
        thresh = filters.threshold_otsu(gray)
        binary = gray > thresh
        return Image.fromarray((binary * 255).astype(np.uint8))

    @staticmethod
    def clustering(image):
        segments = slic(np.array(image), n_segments=100, compactness=10)
        out = label2rgb(segments, np.array(image), kind='avg')
        return Image.fromarray((out * 255).astype(np.uint8))

    @staticmethod
    def contours(image):
        gray = color.rgb2gray(np.array(image))
        edges = filters.sobel(gray)
        return Image.fromarray((edges * 255).astype(np.uint8))

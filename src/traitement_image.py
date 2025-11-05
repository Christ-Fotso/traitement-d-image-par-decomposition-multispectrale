from PIL import Image
import numpy as np

class TraitementImage:
    @staticmethod
    def traiter_rgb(image, r_value, g_value, b_value):
        image_np = np.array(image)
        image_np[:, :, 0] = np.clip(r_value, 0, 255)
        image_np[:, :, 1] = np.clip(g_value, 0, 255)
        image_np[:, :, 2] = np.clip(b_value, 0, 255)
        return Image.fromarray(image_np)

    @staticmethod
    def redimensionner(image, largeur, hauteur):
        return image.resize((largeur, hauteur))

    @staticmethod
    def decomposer_rgb(image):
        r, g, b = image.split()

        r_image = Image.merge("RGB", (r, Image.new("L", r.size), Image.new("L", r.size)))
        g_image = Image.merge("RGB", (Image.new("L", g.size), g, Image.new("L", g.size)))
        b_image = Image.merge("RGB", (Image.new("L", b.size), Image.new("L", b.size), b))

        return r_image, g_image, b_image

    @staticmethod
    def fusionner_rgb(r_image, g_image, b_image):
        r, _, _ = r_image.split()
        _, g, _ = g_image.split()
        _, _, b = b_image.split()

        return Image.merge("RGB", (r, g, b))

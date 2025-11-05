from PIL import Image, ImageFilter, ImageOps

class FiltreImage:
    @staticmethod
    def appliquer_flou(image):
        return image.filter(ImageFilter.BLUR)

    @staticmethod
    def appliquer_contour(image):
        return image.filter(ImageFilter.CONTOUR)

    @staticmethod
    def appliquer_detail(image):
        return image.filter(ImageFilter.DETAIL)

    @staticmethod
    def renforcer_bords(image):
        return image.filter(ImageFilter.EDGE_ENHANCE)

    @staticmethod
    def renforcer_bords_plus(image):
        return image.filter(ImageFilter.EDGE_ENHANCE_MORE)

    @staticmethod
    def appliquer_gaufrage(image):
        return image.filter(ImageFilter.EMBOSS)

    @staticmethod
    def trouver_bords(image):
        return image.filter(ImageFilter.FIND_EDGES)

    @staticmethod
    def appliquer_nettete(image):
        return image.filter(ImageFilter.SHARPEN)

    @staticmethod
    def appliquer_lisser(image):
        return image.filter(ImageFilter.SMOOTH)

    @staticmethod
    def appliquer_lisser_plus(image):
        return image.filter(ImageFilter.SMOOTH_MORE)

    @staticmethod
    def appliquer_negatif(image):
        r, g, b = image.split()
        r = r.point(lambda p: 255 - p)
        g = g.point(lambda p: 255 - p)
        b = b.point(lambda p: 255 - p)
        return Image.merge('RGB', (r, g, b))

    @staticmethod
    def appliquer_flou_gaussien(image):
        return image.filter(ImageFilter.GaussianBlur)

    @staticmethod
    def appliquer_masque_flou(image):
        return image.filter(ImageFilter.UnsharpMask)

    @staticmethod
    def appliquer_filtre_min(image):
        return image.filter(ImageFilter.MinFilter)

    @staticmethod
    def appliquer_filtre_max(image):
        return image.filter(ImageFilter.MaxFilter)

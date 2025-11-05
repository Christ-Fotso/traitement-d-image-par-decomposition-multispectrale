from PIL import Image, ExifTags

class AnalyseurImage:
    @staticmethod
    def obtenir_info_image(image):
        return {
            "format": image.format,
            "mode": image.mode,
            "taille": image.size,
        }

    @staticmethod
    def obtenir_exif(image):
        exif_data = {}
        if image._getexif():
            for tag, value in image._getexif().items():
                tag_name = ExifTags.TAGS.get(tag, tag)
                exif_data[tag_name] = value
        return exif_data

    @staticmethod
    def obtenir_entetes_bmp(image):
        if image.format != "BMP":
            return "Ce n'est pas un fichier BMP"
        return image.info

    @staticmethod
    def obtenir_entetes_jpeg(image):
        if image.format != "JPEG":
            return "Ce n'est pas un fichier JPEG"
        return image.info

    @staticmethod
    def obtenir_entetes_png(image):
        if image.format != "PNG":
            return "Ce n'est pas un fichier PNG"
        return image.info

    @staticmethod
    def obtenir_entetes_tiff(image):
        if image.format != "TIFF":
            return "Ce n'est pas un fichier TIFF"
        return image.info

    @staticmethod
    def obtenir_entetes_gif(image):
        if image.format != "GIF":
            return "Ce n'est pas un fichier GIF"
        return image.info

    @staticmethod
    def extraire_donnees_brutes(image):
        return list(image.getdata())

    @staticmethod
    def obtenir_geolocalisation(image):
        exif_data = image._getexif()
        if not exif_data:
            return None

        geotagging = {}
        for tag, value in exif_data.items():
            decoded = ExifTags.TAGS.get(tag, tag)
            if decoded == "GPSInfo":
                for t in value:
                    sub_decoded = ExifTags.GPSTAGS.get(t, t)
                    geotagging[sub_decoded] = value[t]
        return geotagging

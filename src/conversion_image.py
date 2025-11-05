from PIL import Image

class ConversionImage:
    @staticmethod
    def convertir_en_sepia(image):
        width, height = image.size
        pixels = image.load()  # create the pixel map

        for py in range(height):
            for px in range(width):
                r, g, b = image.getpixel((px, py))

                tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                tb = int(0.272 * r + 0.534 * g + 0.131 * b)

                if tr > 255:
                    tr = 255

                if tg > 255:
                    tg = 255

                if tb > 255:
                    tb = 255

                pixels[px, py] = (tr, tg, tb)

        return image

    @staticmethod
    def convertir_en_cmjn(image):
        return image.convert('CMYK')

    @staticmethod
    def convertir_en_yuv(image):
        return image.convert('YCbCr')

    @staticmethod
    def convertir_en_hsv(image):
        return image.convert('HSV')

    @staticmethod
    def convertir_en_hsl(image):
        # Not directly supported by PIL, needs custom implementation
        image = image.convert('RGB')
        return image.convert('HSL')
    from PIL import Image
    @staticmethod
    def convertir_en_grayscale(image):
        return image.convert("L")

import numpy as np
from numpy.linalg import inv, svd
from scipy.fft import fft2, ifft2
import matplotlib.pyplot as plt

# Classe pour manipuler les matrices
class ManipulationMatrices:
    @staticmethod
    def transposition(matrice):
        return np.transpose(matrice)

    @staticmethod
    def inversion(matrice):
        return inv(matrice)

    @staticmethod
    def multiplication(matrice1, matrice2):
        return np.dot(matrice1, matrice2)

    @staticmethod
    def rotation(matrice, angle):
        angle_radian = np.deg2rad(angle)
        cos_val, sin_val = np.cos(angle_radian), np.sin(angle_radian)
        rotation_matrix = np.array([
            [cos_val, -sin_val],
            [sin_val, cos_val]
        ])
        return np.dot(matrice, rotation_matrix)

    @staticmethod
    def redimensionnement(matrice, new_shape):
        return np.resize(matrice, new_shape)

    @staticmethod
    def recadrage(matrice, start_row, start_col, end_row, end_col):
        return matrice[start_row:end_row, start_col:end_col]

    @staticmethod
    def transformation_fourier(matrice):
        return fft2(matrice)

    @staticmethod
    def filtrage_frequentiel(matrice, seuil):
        matrice_fft = fft2(matrice)
        matrice_fft[np.abs(matrice_fft) < seuil] = 0
        return ifft2(matrice_fft)

    @staticmethod
    def decomposition_svd(matrice):
        return svd(matrice)

    @staticmethod
    def visualiser_matrice(matrice):
        plt.imshow(matrice, cmap='gray')
        plt.colorbar()
        plt.show()

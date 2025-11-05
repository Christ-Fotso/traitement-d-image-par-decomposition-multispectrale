from PIL import Image
from tkinter import filedialog, simpledialog, messagebox
import requests
from io import BytesIO

class ChargeurImage:
    @staticmethod
    def charger_depuis_fichier():
        chemin_fichier = filedialog.askopenfilename()
        if chemin_fichier:
            return Image.open(chemin_fichier)
        return None

    @staticmethod
    def charger_depuis_url():
        url = simpledialog.askstring("Entrer URL", "Entrez l'URL de l'image :")
        if url:
            try:
                response = requests.get(url)
                return Image.open(BytesIO(response.content))
            except Exception as e:
                messagebox.showerror("Erreur", str(e))
        return None

    @staticmethod
    def sauvegarder_image(image):
        chemin_fichier = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("All files", "*.*")])
        if chemin_fichier:
            try:
                image.save(chemin_fichier)
                messagebox.showinfo("Sauvegarde", "L'image a été sauvegardée avec succès.")
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

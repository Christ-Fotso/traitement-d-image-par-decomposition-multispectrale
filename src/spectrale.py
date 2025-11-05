import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import numpy as np
import matplotlib.pyplot as plt
from tkinterdnd2 import TkinterDnD


class Spectrale:
    @staticmethod
    def decomposer_multispectrale(image):
        r, g, b = image.split()
        black = Image.new('L', image.size)
        r_image = Image.merge('RGB', (r, black, black))
        g_image = Image.merge('RGB', (black, g, black))
        b_image = Image.merge('RGB', (black, black, b))
        return [r_image, g_image, b_image]

    @staticmethod
    def decomposer_hyperspectrale(image):
        r, g, b = image.split()
        black = Image.new('L', image.size)
        cyan = Image.merge('RGB', (black, g, b))
        magenta = Image.merge('RGB', (r, black, b))
        yellow = Image.merge('RGB', (r, g, black))
        white = Image.merge('RGB', (r, g, b))
        return [r, g, b, cyan, magenta, yellow, white]

    @staticmethod
    def decomposer_spectre_rgb(image):
        r, g, b = image.split()
        black = Image.new('L', image.size)
        r_image = Image.merge('RGB', (r, black, black))
        g_image = Image.merge('RGB', (black, g, black))
        b_image = Image.merge('RGB', (black, black, b))
        return [r_image, g_image, b_image]

    @staticmethod
    def afficher_images(images, noms, fenetre_title):
        fenetre = tk.Toplevel()
        fenetre.title(fenetre_title)

        for i, (img, nom) in enumerate(zip(images, noms)):
            img_tk = ImageTk.PhotoImage(img)
            canvas = tk.Canvas(fenetre, width=img.width, height=img.height)
            canvas.create_image(0, 0, anchor="nw", image=img_tk)
            canvas.image = img_tk
            canvas.grid(row=0, column=i, padx=10, pady=10)

        bouton_save = ttk.Button(fenetre, text="Save", command=lambda: Spectrale.sauvegarder_images(images, noms))
        bouton_save.grid(row=1, column=len(images) // 2, pady=10)

    @staticmethod
    def sauvegarder_images(images, noms):
        for img, nom in zip(images, noms):
            img.save(f"{nom}.png")
        messagebox.showinfo("Enregistrement", "Les images ont été enregistrées avec succès.")

class Application(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()
        self.title("Traitement des Images Numériques")
        self.geometry("1200x800")
        self.image_originale = None
        self.image_traitee = None
        self.historique = []
        self.creer_widgets()

    def creer_widgets(self):
        self.frame_principale = ttk.Frame(self)
        self.frame_principale.pack(fill=tk.BOTH, expand=True)

        self.canvas_image = tk.Canvas(self.frame_principale, bg="gray", width=800, height=800)
        self.canvas_image.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.frame_boutons = ttk.Frame(self.frame_principale)
        self.frame_boutons.pack(side=tk.RIGHT, fill=tk.Y)

        self.scrollable_frame_boutons = ttk.Frame(self.frame_boutons)
        self.scrollable_frame_boutons.pack(fill=tk.BOTH, expand=True)

        self.bouton_retour_arriere = ttk.Button(self.scrollable_frame_boutons, text="Retour arrière", command=self.retour_arriere)
        self.bouton_sauvegarder = ttk.Button(self.scrollable_frame_boutons, text="Sauvegarder", command=self.sauvegarder_image)
        self.bouton_redimensionner = ttk.Button(self.scrollable_frame_boutons, text="Redimensionner", command=self.redimensionner_image)
        self.bouton_traiter_rgb = ttk.Button(self.scrollable_frame_boutons, text="Traiter RGB", command=self.afficher_page_traitement_rgb)
        self.bouton_afficher_histogramme = ttk.Button(self.scrollable_frame_boutons, text="Afficher Histogramme", command=self.afficher_histogramme)
        self.bouton_filtres = ttk.Button(self.scrollable_frame_boutons, text="Filtres", command=self.afficher_filtres)
        self.bouton_conversions = ttk.Button(self.scrollable_frame_boutons, text="Conversions", command=self.afficher_conversions)
        self.bouton_decomposer_multispectrale = ttk.Button(self.scrollable_frame_boutons, text="Décomposer Multispectrale", command=self.decomposer_multispectrale)
        self.bouton_decomposer_hyperspectrale = ttk.Button(self.scrollable_frame_boutons, text="Décomposer Hyperspectrale", command=self.decomposer_hyperspectrale)
        self.bouton_decomposer_spectre_rgb = ttk.Button(self.scrollable_frame_boutons, text="Décomposer Spectre RGB", command=self.decomposer_spectre_rgb)

        for bouton in [self.bouton_retour_arriere, self.bouton_sauvegarder, self.bouton_redimensionner, self.bouton_traiter_rgb, self.bouton_afficher_histogramme, self.bouton_filtres, self.bouton_conversions, self.bouton_decomposer_multispectrale, self.bouton_decomposer_hyperspectrale, self.bouton_decomposer_spectre_rgb]:
            bouton.pack(fill=tk.X, pady=2)

    def decomposer_multispectrale(self):
        if self.image_traitee:
            images = Spectrale.decomposer_multispectrale(self.image_traitee)
            noms = ["rouge", "vert", "bleu"]
            Spectrale.afficher_images(images, noms, "Décomposition Multispectrale")

    def decomposer_hyperspectrale(self):
        if self.image_traitee:
            images = Spectrale.decomposer_hyperspectrale(self.image_traitee)
            noms = ["rouge", "vert", "bleu", "cyan", "magenta", "jaune", "blanc"]
            Spectrale.afficher_images(images, noms, "Décomposition Hyperspectrale")

    def decomposer_spectre_rgb(self):
        if self.image_traitee:
            images = Spectrale.decomposer_spectre_rgb(self.image_traitee)
            noms = ["rouge", "vert", "bleu"]
            Spectrale.afficher_images(images, noms, "Décomposition Spectre RGB")

    def retour_arriere(self):
        if len(self.historique) > 1:
            self.historique.pop()
            self.image_traitee = self.historique[-1]
            self.afficher_image(self.image_traitee)

    def sauvegarder_image(self):
        if self.image_traitee:
            chemin_fichier = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("All files", "*.*")])
            if chemin_fichier:
                self.image_traitee.save(chemin_fichier)

    def redimensionner_image(self):
        largeur_actuelle, hauteur_actuelle = self.image_traitee.size
        largeur = simpledialog.askinteger("Largeur", f"Entrez la nouvelle largeur (actuelle: {largeur_actuelle}):")
        hauteur = simpledialog.askinteger("Hauteur", f"Entrez la nouvelle hauteur (actuelle: {hauteur_actuelle}):")
        if largeur and hauteur:
            self.image_traitee = self.image_traitee.resize((largeur, hauteur))
            self.afficher_image(self.image_traitee)
            self.ajouter_historique(self.image_traitee)

    def afficher_page_traitement_rgb(self):
        fenetre = tk.Toplevel(self)
        fenetre.title("Traitement RGB")

        r_value, g_value, b_value = tk.IntVar(), tk.IntVar(), tk.IntVar()
        r_value.set(255)
        g_value.set(255)
        b_value.set(255)

        tk.Label(fenetre, text="Rouge").pack()
        tk.Scale(fenetre, from_=0, to=255, orient=tk.HORIZONTAL, variable=r_value).pack(fill=tk.X)
        tk.Label(fenetre, text="Vert").pack()
        tk.Scale(fenetre, from_=0, to=255, orient=tk.HORIZONTAL, variable=g_value).pack(fill=tk.X)
        tk.Label(fenetre, text="Bleu").pack()
        tk.Scale(fenetre, from_=0, to=255, orient=tk.HORIZONTAL, variable=b_value).pack(fill=tk.X)

        bouton_valider = ttk.Button(fenetre, text="Valider", command=lambda: self.traiter_rgb(r_value.get(), g_value.get(), b_value.get()))
        bouton_reinitialiser = ttk.Button(fenetre, text="Réinitialiser", command=self.reinitialiser_rgb)

        bouton_valider.pack(fill=tk.X, padx=10, pady=5)
        bouton_reinitialiser.pack(fill=tk.X, padx=10, pady=5)

    def traiter_rgb(self, r_value, g_value, b_value):
        self.image_traitee = TraitementImage.traiter_rgb(self.image_originale, r_value, g_value, b_value)
        self.afficher_image(self.image_traitee)
        self.ajouter_historique(self.image_traitee)

    def reinitialiser_rgb(self):
        self.image_traitee = self.image_originale
        self.afficher_image(self.image_traitee)

    def afficher_histogramme(self):
        if self.image_traitee is not None:
            image_array = np.array(self.image_traitee)
            plt.figure(figsize=(10, 4))

            for i, color in enumerate(['r', 'g', 'b']):
                plt.subplot(1, 3, i + 1)
                plt.hist(image_array[:, :, i].ravel(), bins=256, color=color, alpha=0.8)
                plt.title(f'Histogramme {color.upper()}')

            plt.show()

    def afficher_filtres(self):
        if self.boutons_filtres[0].winfo_ismapped():
            for bouton in self.boutons_filtres:
                bouton.pack_forget()
        else:
            for bouton in self.boutons_filtres:
                bouton.pack(fill=tk.X, pady=2)

    def afficher_conversions(self):
        if self.boutons_conversions[0].winfo_ismapped():
            for bouton in self.boutons_conversions:
                bouton.pack_forget()
        else:
            for bouton in self.boutons_conversions:
                bouton.pack(fill=tk.X, pady=2)

    def charger_image(self, source):
        if source == "fichier":
            chemin_fichier = filedialog.askopenfilename()
            self.image_originale = ChargeurImage.charger_depuis_fichier(chemin_fichier)
        else:
            url = simpledialog.askstring("Entrer URL", "Entrez l'URL de l'image :")
            self.image_originale = ChargeurImage.charger_depuis_url(url)
        if self.image_originale:
            self.image_traitee = self.image_originale
            self.historique = [self.image_traitee]  # Réinitialiser l'historique
            self.afficher_image(self.image_traitee)

    def afficher_image(self, image):
        image_tk = ImageTk.PhotoImage(image)
        self.canvas_image.create_image(0, 0, anchor="nw", image=image_tk)
        self.canvas_image.image = image_tk
        self.canvas_image.config(scrollregion=self.canvas_image.bbox("all"))

    def ajouter_historique(self, image):
        self.historique.append(image)

    def run(self):
        self.mainloop()

if __name__ == "__main__":
    app = Application()
    app.run()

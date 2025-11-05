import tkinter as tk
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk
import customtkinter as ctk
from src.chargeur_image import ChargeurImage
from src.analyseur_image import AnalyseurImage
from src.filtre_image import FiltreImage
from src.traitement_image import TraitementImage
from src.segmentation_image import Segmentation  # Importation des fonctions de segmentation
import matplotlib.pyplot as plt

class Application(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()
        self.title("Traitement des Images Numériques - Philippe Livolsi")
        self.geometry("1000x700")
        
        # Set appearance mode and default color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        
        self.image_originale = None
        self.image_traitee = None
        self.historique = []
        self.filtres_affiches = False

        self.creer_widgets()

    def creer_widgets(self):
        # Frame principale
        self.frame_principale = ctk.CTkFrame(self)
        self.frame_principale.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Canvas pour l'affichage des images avec scrollbars
        self.canvas_frame = ctk.CTkFrame(self.frame_principale)
        self.canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.canvas_image = tk.Canvas(self.canvas_frame, bg="gray", width=600, height=600, scrollregion=(0, 0, 1000, 1000))
        self.scroll_x = ctk.CTkScrollbar(self.canvas_frame, orientation=tk.HORIZONTAL, command=self.canvas_image.xview)
        self.scroll_y = ctk.CTkScrollbar(self.canvas_frame, orientation=tk.VERTICAL, command=self.canvas_image.yview)
        self.canvas_image.configure(xscrollcommand=self.scroll_x.set, yscrollcommand=self.scroll_y.set)

        self.canvas_image.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        # Frame pour les boutons
        self.frame_boutons = ctk.CTkFrame(self.frame_principale)
        self.frame_boutons.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        # Boutons de contrôle
        self.bouton_retour_arriere = ctk.CTkButton(self.frame_boutons, text="Retour arrière", command=self.retour_arriere)
        self.bouton_sauvegarder = ctk.CTkButton(self.frame_boutons, text="Sauvegarder", command=self.sauvegarder_image)
        self.bouton_afficher_entetes = ctk.CTkButton(self.frame_boutons, text="Afficher En-têtes", command=self.afficher_entetes)

        self.bouton_redimensionner = ctk.CTkButton(self.frame_boutons, text="Redimensionner", command=lambda: self.appliquer_traitement(TraitementImage.redimensionner))
        self.bouton_traiter_rgb = ctk.CTkButton(self.frame_boutons, text="Traiter RGB", command=lambda: self.appliquer_traitement(TraitementImage.traiter_rgb))
        self.bouton_filtres = ctk.CTkButton(self.frame_boutons, text="Filtres", command=self.afficher_filtres)
        self.bouton_afficher_matrice = ctk.CTkButton(self.frame_boutons, text="Afficher Matrice", command=self.afficher_matrice_image)
        self.bouton_afficher_statistiques = ctk.CTkButton(self.frame_boutons, text="Afficher Statistiques", command=self.afficher_statistiques)

        self.bouton_retour_arriere.pack(fill=tk.X, pady=5)
        self.bouton_sauvegarder.pack(fill=tk.X, pady=5)
        self.bouton_redimensionner.pack(fill=tk.X, pady=5)
        self.bouton_traiter_rgb.pack(fill=tk.X, pady=5)
        self.bouton_filtres.pack(fill=tk.X, pady=5)
        self.bouton_afficher_matrice.pack(fill=tk.X, pady=5)
        self.bouton_afficher_entetes.pack(fill=tk.X, pady=5)
        self.bouton_afficher_statistiques.pack(fill=tk.X, pady=5)

        # Boutons de filtres
        self.boutons_filtres = []
        self.boutons_filtres.append(ctk.CTkButton(self.frame_boutons, text="Flou", command=lambda: self.appliquer_filtre(FiltreImage.appliquer_flou)))
        self.boutons_filtres.append(ctk.CTkButton(self.frame_boutons, text="Négatif", command=lambda: self.appliquer_filtre(FiltreImage.appliquer_negatif)))
        # Ajouter d'autres filtres ici...

        for bouton in self.boutons_filtres:
            bouton.pack(fill=tk.X, pady=5)

        # Ajout des boutons pour les opérations de matrice
        self.bouton_transposer = ctk.CTkButton(self.frame_boutons, text="Transposer", command=lambda: self.appliquer_traitement(TraitementImage.transposer))
        self.bouton_inverser = ctk.CTkButton(self.frame_boutons, text="Inverser", command=lambda: self.appliquer_traitement(TraitementImage.inverser))
        self.bouton_multiplier = ctk.CTkButton(self.frame_boutons, text="Multiplier", command=lambda: self.appliquer_traitement(TraitementImage.multiplier))
        self.bouton_rotation = ctk.CTkButton(self.frame_boutons, text="Rotation", command=lambda: self.appliquer_traitement(TraitementImage.rotation))
        self.bouton_recadrer = ctk.CTkButton(self.frame_boutons, text="Recadrer", command=lambda: self.appliquer_traitement(TraitementImage.recadrer))
        self.bouton_transformation_fourier = ctk.CTkButton(self.frame_boutons, text="Transformation de Fourier", command=lambda: self.appliquer_traitement(TraitementImage.transformation_fourier))
        self.bouton_svd = ctk.CTkButton(self.frame_boutons, text="Décomposition SVD", command=lambda: self.appliquer_traitement(TraitementImage.decomposition_svd))

        self.bouton_transposer.pack(fill=tk.X, pady=5)
        self.bouton_inverser.pack(fill=tk.X, pady=5)
        self.bouton_multiplier.pack(fill=tk.X, pady=5)
        self.bouton_rotation.pack(fill=tk.X, pady=5)
        self.bouton_recadrer.pack(fill=tk.X, pady=5)
        self.bouton_transformation_fourier.pack(fill=tk.X, pady=5)
        self.bouton_svd.pack(fill=tk.X, pady=5)

        # Ajout des boutons de segmentation
        self.bouton_seuillage = ctk.CTkButton(self.frame_boutons, text="Seuillage", command=self.seuillage)
        self.bouton_clustering = ctk.CTkButton(self.frame_boutons, text="Clustering K-means", command=self.clustering)
        self.bouton_contours = ctk.CTkButton(self.frame_boutons, text="Contours", command=self.contours)

        self.bouton_seuillage.pack(fill=tk.X, pady=5)
        self.bouton_clustering.pack(fill=tk.X, pady=5)
        self.bouton_contours.pack(fill=tk.X, pady=5)

        # Menu
        self.menu_bar = tk.Menu(self)
        self.config(menu=self.menu_bar)

        self.menu_fichier = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Fichier", menu=self.menu_fichier)
        self.menu_fichier.add_command(label="Charger Image depuis Fichier", command=lambda: self.charger_image("fichier"))
        self.menu_fichier.add_command(label="Charger Image depuis URL", command=lambda: self.charger_image("url"))
        self.menu_fichier.add_separator()
        self.menu_fichier.add_command(label="Quitter", command=self.quit)

        self.menu_aide = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Aide", menu=self.menu_aide)

        # Support du glisser-déposer
        self.canvas_image.drop_target_register(DND_FILES)
        self.canvas_image.dnd_bind('<<Drop>>', self.charger_image_depuis_drag_and_drop)

    def afficher_filtres(self):
        if self.boutons_filtres[0].winfo_ismapped():
            for bouton in self.boutons_filtres:
                bouton.pack_forget()
        else:
            for bouton in self.boutons_filtres:
                bouton.pack(fill=tk.X, pady=5)

    def charger_image(self, source):
        if source == "fichier":
            self.image_originale = ChargeurImage.charger_depuis_fichier()
        else:
            self.image_originale = ChargeurImage.charger_depuis_url()
        if self.image_originale:
            self.image_traitee = self.image_originale
            self.historique.append(self.image_traitee)
            self.afficher_image(self.image_traitee, self.canvas_image)

    def charger_image_depuis_drag_and_drop(self, event):
        chemin_fichier = event.data
        self.image_originale = Image.open(chemin_fichier)
        if self.image_originale:
            self.image_traitee = self.image_originale
            self.historique.append(self.image_traitee)
            self.afficher_image(self.image_traitee, self.canvas_image)

    def afficher_image(self, image, canvas):
        image_tk = ImageTk.PhotoImage(image)
        canvas.create_image(0, 0, anchor="nw", image=image_tk)
        canvas.image = image_tk
        canvas.config(scrollregion=canvas.bbox("all"))

    def appliquer_filtre(self, filtre):
        self.image_traitee = filtre(self.image_traitee)
        self.historique.append(self.image_traitee)
        self.afficher_image(self.image_traitee, self.canvas_image)

    def appliquer_traitement(self, traitement):
        self.image_traitee = traitement(self.image_traitee)
        self.historique.append(self.image_traitee)
        self.afficher_image(self.image_traitee, self.canvas_image)

    def retour_arriere(self):
        if len(self.historique) > 1:
            self.historique.pop()
            self.image_traitee = self.historique[-1]
            self.afficher_image(self.image_traitee, self.canvas_image)

    def sauvegarder_image(self):
        ChargeurImage.sauvegarder_image(self.image_traitee)

    def afficher_matrice_image(self):
        if self.image_traitee:
            matrix = self.image_traitee.getdata()
            matrix_window = tk.Toplevel(self)
            matrix_window.title("Matrice de l'image")

            text_widget = tk.Text(matrix_window, wrap="none")
            text_widget.pack(fill=tk.BOTH, expand=True)

            scroll_y = ctk.Scrollbar(text_widget, orient="vertical", command=text_widget.yview)
            scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
            text_widget.configure(yscrollcommand=scroll_y.set)

            scroll_x = ctk.Scrollbar(text_widget, orient="horizontal", command=text_widget.xview)
            scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
            text_widget.configure(xscrollcommand=scroll_x.set)

            width, height = self.image_traitee.size
            pixel_matrix = list(matrix)

            if self.image_traitee.mode == "RGBA":
                for y in range(height):
                    line = pixel_matrix[y * width:(y + 1) * width]
                    line_text = ' '.join(f'({r},{g},{b},{a})' for r, g, b, a in line)
                    text_widget.insert(tk.END, line_text + "\n")
            elif self.image_traitee.mode == "RGB":
                for y in range(height):
                    line = pixel_matrix[y * width:(y + 1) * width]
                    line_text = ' '.join(f'({r},{g},{b})' for r, g, b in line)
                    text_widget.insert(tk.END, line_text + "\n")
            elif self.image_traitee.mode == "L":
                for y in range(height):
                    line = pixel_matrix[y * width:(y + 1) * width]
                    line_text = ' '.join(f'{v}' for v in line)
                    text_widget.insert(tk.END, line_text + "\n")
            else:
                for y in range(height):
                    line = pixel_matrix[y * width:(y + 1) * width]
                    line_text = ' '.join(map(str, line))
                    text_widget.insert(tk.END, line_text + "\n")

    def afficher_statistiques(self):
        if self.image_traitee:
            # Convertir l'image en mode RGB si elle est en RGBA pour éviter les problèmes avec l'alpha
            if self.image_traitee.mode == "RGBA":
                image_rgb = self.image_traitee.convert("RGB")
            else:
                image_rgb = self.image_traitee

            # Calculer les histogrammes
            r, g, b = image_rgb.split()
            hist_r = r.histogram()
            hist_g = g.histogram()
            hist_b = b.histogram()

            # Créer les graphiques
            fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
            axes[0].bar(range(256), hist_r, color='red')
            axes[0].set_title('Histogramme Rouge')
            axes[1].bar(range(256), hist_g, color='green')
            axes[1].set_title('Histogramme Vert')
            axes[2].bar(range(256), hist_b, color='blue')
            axes[2].set_title('Histogramme Bleu')

            plt.show()

    def afficher_entetes(self):
        if self.image_traitee:
            AnalyseurImage.analyser_et_afficher_entetes(self.image_traitee)

    def seuillage(self):
        if self.image_traitee:
            image_seuillage = Segmentation.seuillage(self.image_traitee)
            self.historique.append(image_seuillage)
            self.afficher_image(image_seuillage, self.canvas_image)

    def clustering(self):
        if self.image_traitee:
            image_clustering = Segmentation.clustering(self.image_traitee)
            self.historique.append(image_clustering)
            self.afficher_image(image_clustering, self.canvas_image)

    def contours(self):
        if self.image_traitee:
            image_contours = Segmentation.contours(self.image_traitee)
            self.historique.append(image_contours)
            self.afficher_image(image_contours, self.canvas_image)

    def run(self):
        self.mainloop()

if __name__ == "__main__":
    app = Application()
    app.run()

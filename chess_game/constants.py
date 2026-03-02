import pygame
import os
from typing import Tuple

# Configuration de la fenêtre / échiquier
Width: int = 700       # Largeur de la fenêtre en pixels
Height: int = 700      # Hauteur de la fenêtre en pixels
Rows: int = 8          # Nombre de lignes sur l'échiquier
Cols: int = 8          # Nombre de colonnes sur l'échiquier
Square: int = Width // Rows  # Taille de chaque case de l'échiquier

# Couleurs (RGB)
Bg: Tuple[int, int, int] = (47, 79, 79)       # Couleur de fond de la fenêtre
Black: Tuple[int, int, int] = (0, 0, 0)       # Couleur noire (pièces ou cases)
White: Tuple[int, int, int] = (255, 255, 255) # Couleur blanche (pièces ou cases)
Beige: Tuple[int, int, int] = (245, 245, 220) # Couleur claire pour les cases
Green: Tuple[int, int, int] = (14, 184, 14)   # Couleur verte pour surlignage / fond
Grey: Tuple[int, int, int] = (200, 200, 200)  # Couleur grise pour interface / surlignage

# Fonction utilitaire pour charger et redimensionner les images
def load_image(filename: str) -> pygame.Surface:
    """
    Charge une image et la redimensionne à la taille d'une case de l'échiquier.

    Args:
        filename (str): Nom du fichier image.

    Returns:
        pygame.Surface: Image redimensionnée.
    """
    path = os.path.join("chess_game", "chess_images", filename)
    try:
        image = pygame.image.load(path)
        return pygame.transform.scale(image, (Square, Square))
    except pygame.error as e:
        print(f"Erreur lors du chargement de l'image {filename}: {e}")
        raise SystemExit(e)

# Images des pièces noires
Black_Knight: pygame.Surface = load_image("NB.png")  # Cavalier noir
Black_Bishop: pygame.Surface = load_image("BB.png")  # Fou noir
Black_King: pygame.Surface = load_image("KB.png")    # Roi noir
Black_Pawn: pygame.Surface = load_image("PB.png")    # Pion noir
Black_Queen: pygame.Surface = load_image("QB.png")   # Reine noire
Black_Rook: pygame.Surface = load_image("RB.png")    # Tour noire

# Images des pièces blanches
White_Knight: pygame.Surface = load_image("NW.png")  # Cavalier blanc
White_Bishop: pygame.Surface = load_image("BW.png")  # Fou blanc
White_King: pygame.Surface = load_image("KW.png")    # Roi blanc
White_Pawn: pygame.Surface = load_image("PW.png")    # Pion blanc
White_Queen: pygame.Surface = load_image("QW.png")   # Reine blanche
White_Rook: pygame.Surface = load_image("RW.png")    # Tour blanche

import pygame
from chess_game.constants import *
from chess_game.game import Game

# Initialisation de Pygame
pygame.init()
clock = pygame.time.Clock()

# Création de la fenêtre du jeu
Win = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("Jeu d'échecs")


def get_positions(x: int, y: int) -> tuple[int, int]:
    """
    Convertit les coordonnées de la souris en indices de la grille (ligne, colonne).

    Args:
        x (int): Position horizontale de la souris.
        y (int): Position verticale de la souris.

    Returns:
        tuple[int, int]: Indices de la ligne et de la colonne correspondants.
    """
    row = y // Square
    col = x // Square
    # Limite la sélection à l'intérieur de l'échiquier
    row = min(max(row, 0), Rows - 1)
    col = min(max(col, 0), Cols - 1)
    return row, col


def main() -> None:
    """
    Boucle principale du jeu d'échecs.
    
    Gère :
        - Les événements Pygame (clics, touches, fermeture de fenêtre)
        - La sélection et le déplacement des pièces
        - La mise à jour de l'affichage
        - La détection de fin de partie et le reset
    """
    run: bool = True
    game_over: bool = False
    FPS: int = 60

    # Initialisation de l'objet Game avec les paramètres de la grille et la fenêtre
    game = Game(Width, Height, Rows, Cols, Square, Win)

    while run:
        # Limitation du nombre de frames par seconde
        clock.tick(FPS)

        # Mise à jour de l'affichage
        game.update_window()

        # Vérification si le jeu est terminé
        if game.check_game():
            game_over = True

        # Boucle d'événements
        for event in pygame.event.get():
            # Fermeture du jeu
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                return

            # Redémarrage du jeu avec la touche Espace si partie terminée
            if event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_SPACE:
                    game.reset()
                    game_over = False

            # Gestion des clics de souris pour sélectionner et déplacer les pièces
            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                if pygame.mouse.get_pressed()[0]:  # Clic gauche
                    x, y = pygame.mouse.get_pos()
                    row, col = get_positions(x, y)
                    game.select(row, col)
                    # Vérifie que la pièce sélectionnée correspond bien au joueur
                    # (corrige le bug de la tour blanche/noire si nécessaire)
                    selected_piece = game.board.get_piece(row, col)
                    if selected_piece and selected_piece.color != game.turn:
                        game.selected = None  # Déselectionne la pièce si mauvaise couleur


if __name__ == "__main__":
    main()
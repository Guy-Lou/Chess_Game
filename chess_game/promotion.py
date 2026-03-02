import pygame
from .constants import *
from .Pieces import Queen, Rook, Bishop, Knight

def promote_pawn(color: str, row: int, col: int, square: int):
    """
    Affiche une interface pour que l'utilisateur choisisse la pièce
    lors de la promotion d'un pion.

    Args:
        color (str): Couleur du pion à promouvoir.
        row (int): Ligne où le pion est promu.
        col (int): Colonne où le pion est promu.
        square (int): Taille d'une case.

    Returns:
        Piece: La pièce choisie par l'utilisateur (Queen, Rook, Bishop, Knight).
    """
    pygame.init()
    screen = pygame.display.get_surface()
    if screen is None:
        screen = pygame.display.set_mode((square*8, square*8))

    # Crée des images pour chaque option
    options = [
        Queen(square, White_Queen if color == White else Black_Queen, color, "Queen", row, col),
        Rook(square, White_Rook if color == White else Black_Rook, color, "Rook", row, col),
        Bishop(square, White_Bishop if color == White else Black_Bishop, color, "Bishop", row, col),
        Knight(square, White_Knight if color == White else Black_Knight, color, "Knight", row, col)
    ]

    running = True
    chosen_piece = None

    # Crée un menu simple centré sur l'écran
    menu_width = square * 4
    menu_height = square
    menu_x = (8*square - menu_width) // 2
    menu_y = (8*square - menu_height) // 2

    while running:
        pygame.draw.rect(screen, (200, 200, 200), (menu_x, menu_y, menu_width, menu_height))
        for i, piece in enumerate(options):
            screen.blit(piece.image, (menu_x + i*square, menu_y))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                chosen_piece = options[0]  # default Queen if user closes window
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if menu_y <= my <= menu_y + square:
                    index = (mx - menu_x) // square
                    if 0 <= index < 4:
                        chosen_piece = options[index]
                        running = False

    return chosen_piece
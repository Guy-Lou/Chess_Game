import pygame
from .Pieces import *
from .constants import *
from .promotion import promote_pawn

class newBoard:
    """
    Classe représentant un plateau d'échecs et gérant les déplacements
    ainsi que les règles spéciales :
    - Roque (petit et grand)
    - Prise en passant
    - Promotion des pions
    - Règle des 50 coups
    """

    def __init__(self, Width, Height, Rows, Cols, Square, Win):
        """
        Initialise le plateau avec les pièces à leur position de départ.

        Args:
            Width (int): Largeur de la fenêtre.
            Height (int): Hauteur de la fenêtre.
            Rows (int): Nombre de lignes.
            Cols (int): Nombre de colonnes.
            Square (int): Taille d'une case.
            Win (pygame.Surface): Surface de dessin Pygame.
        """
        self.Width = Width
        self.Height = Height
        self.Square = Square
        self.Rows = Rows
        self.Cols = Cols
        self.Win = Win
        self.Board = []  # Tableau 2D contenant les pièces ou 0
        self.rules_50_move = 0  # Compteur pour la règle des 50 coups
        self.create_Board()

    def create_Board(self):
        """
        Crée et initialise le plateau avec les pièces
        dans leur position de départ.
        """
        for row in range(self.Rows):
            self.Board.append([0 for _ in range(self.Cols)])
            for col in range(self.Cols):
                # Placement des pions
                if row == 1:
                    self.Board[row][col] = Pawn(self.Square, Black_Pawn, Black, "Pawn", row, col)
                if row == 6:
                    self.Board[row][col] = Pawn(self.Square, White_Pawn, White, "Pawn", row, col)

                # Placement des pièces noires
                if row == 0:
                    if col == 0 or col == 7:
                        self.Board[row][col] = Rook(self.Square, Black_Rook, Black, "Rook", row, col)
                    elif col == 1 or col == 6:
                        self.Board[row][col] = Knight(self.Square, Black_Knight, Black, "Knight", row, col)
                    elif col == 2 or col == 5:
                        self.Board[row][col] = Bishop(self.Square, Black_Bishop, Black, "Bishop", row, col)
                    elif col == 3:
                        self.Board[row][col] = Queen(self.Square, Black_Queen, Black, "Queen", row, col)
                    elif col == 4:
                        self.Board[row][col] = King(self.Square, Black_King, Black, "King", row, col)

                # Placement des pièces blanches
                if row == 7:
                    if col == 0 or col == 7:
                        self.Board[row][col] = Rook(self.Square, White_Rook, White, "Rook", row, col)
                    elif col == 1 or col == 6:
                        self.Board[row][col] = Knight(self.Square, White_Knight, White, "Knight", row, col)
                    elif col == 2 or col == 5:
                        self.Board[row][col] = Bishop(self.Square, White_Bishop, White, "Bishop", row, col)
                    elif col == 3:
                        self.Board[row][col] = Queen(self.Square, White_Queen, White, "Queen", row, col)
                    elif col == 4:
                        self.Board[row][col] = King(self.Square, White_King, White, "King", row, col)

    def get_piece(self, row, col):
        """
        Retourne la pièce présente à la position (row, col).

        Args:
            row (int): Ligne de la pièce.
            col (int): Colonne de la pièce.

        Returns:
            Piece | int: La pièce à la position ou 0 si vide.
        """
        return self.Board[row][col]

    def move(self, piece, row, col):
        """
        Déplace une pièce sur le plateau en gérant :
        - Déplacement normal
        - Règle des 50 coups
        - Roque
        - Prise en passant
        - Promotion des pions

        Args:
            piece (Piece): La pièce à déplacer.
            row (int): La ligne de destination.
            col (int): La colonne de destination.
        """
        # Réinitialisation ou incrément du compteur des 50 coups
        if piece.type == "Pawn" or self.Board[row][col] != 0:
            self.rules_50_move = 0
        else:
            self.rules_50_move += 1

        # Premier déplacement d'un pion
        if piece.type == "Pawn" and piece.first_move:
            piece.first_move = False
            piece.en_passant = True  # Marque le pion comme pouvant être pris en passant

        # Gestion du roque
        if piece.type == "King" and piece.first_move:
            piece.first_move = False
            if col == 6:  # Petit roque
                rook_col = 7
                new_rook_col = 5
            elif col == 2:  # Grand roque
                rook_col = 0
                new_rook_col = 3
            else:
                rook_col = new_rook_col = None

            if rook_col is not None:
                # Déplacement de la tour pour le roque
                self.Board[piece.row][new_rook_col] = Rook(
                    self.Square,
                    White_Rook if piece.color == White else Black_Rook,
                    piece.color,
                    "Rook",
                    piece.row,
                    new_rook_col
                )
                self.Board[piece.row][new_rook_col].first_move = False
                self.Board[piece.row][rook_col] = 0

        # Premier déplacement de la tour
        if piece.type == "Rook" and piece.first_move:
            piece.first_move = False

        # Gestion de la prise en passant
        if piece.color == White and row == 2 and col != piece.col:
            if self.Board[4][col] != 0 and self.Board[3][col].type == "Pawn" and self.Board[3][col].color != piece.color:
                self.Board[3][col] = 0
        elif piece.color == Black and row == 5 and col != piece.col:
            if self.Board[4][col] != 0 and self.Board[4][col].type == "Pawn" and self.Board[4][col].color != piece.color:
                self.Board[4][col] = 0

        # Déplacement normal : échange de positions
        self.Board[piece.row][piece.col], self.Board[row][col] = self.Board[row][col], self.Board[piece.row][piece.col]
        piece.piece_move(row, col)

        # Gestion de la promotion
        if piece.type == "Pawn" and (row == 0 or row == 7):
            promoted_piece = promote_pawn(piece.color, row, col, self.Square)
            self.Board[row][col] = promoted_piece

    def draw_Board(self):
        """
        Dessine le plateau d'échecs avec alternance des couleurs.
        """
        self.Win.fill(Green)
        for row in range(self.Rows):
            for col in range(row % 2, self.Cols, 2):
                pygame.draw.rect(self.Win, White, (col*self.Square, row*self.Square, self.Square, self.Square))

    def draw_piece(self, piece, Win):
        """
        Dessine une pièce sur la fenêtre Pygame.

        Args:
            piece (Piece): La pièce à dessiner.
            Win (pygame.Surface): Surface de dessin.
        """
        Win.blit(piece.image, (piece.x, piece.y))

    def draw_pieces(self):
        """
        Dessine toutes les pièces du plateau.
        """
        for row in range(self.Rows):
            for col in range(self.Cols):
                if self.Board[row][col] != 0:
                    self.draw_piece(self.Board[row][col], self.Win)
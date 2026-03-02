import pygame
from .board import newBoard
from .constants import *

class Game:
    """
    Classe représentant une partie d'échecs.
    Gère :
        - Le plateau (Board)
        - Le tour du joueur (White ou Black)
        - La sélection et les mouvements des pièces
        - Les règles de fin de partie (échec et mat, pat, 50 coups, répétition)
        - L'historique des positions et mouvements pour la détection de répétitions
    """

    def __init__(self, width, height, rows, cols, square, win):
        """
        Initialisation de la partie.
        Args:
            width (int): Largeur de la fenêtre
            height (int): Hauteur de la fenêtre
            rows (int): Nombre de rangées du plateau
            cols (int): Nombre de colonnes du plateau
            square (int): Taille d'une case
            win (pygame.Surface): Surface de rendu
        """
        self.win = win
        self.board = newBoard(width, height, rows, cols, square, win)  # Création du plateau
        self.square = square
        self.selected = None  # Pièce actuellement sélectionnée
        self.turn = White  # White commence toujours
        self.valid_moves = []  # Liste des mouvements valides pour la pièce sélectionnée
        self.black_pieces_left = 16  # Compteur des pièces restantes
        self.white_pieces_left = 16
        self.history_pos = {}  # Historique des positions pour la détection de répétition
        self.history_moves = ""  # Historique des mouvements en notation simplifiée

    def add_position(self, fen: str):
        """
        Ajoute la position actuelle au dictionnaire des positions pour détecter les répétitions.
        Args:
            fen (str): La position du plateau en notation simplifiée (type de pièce et couleur)
        """
        if fen in self.history_pos:
            self.history_pos[fen] += 1
        else:
            self.history_pos[fen] = 1

    def get_fen(self, board):
        """
        Génère une représentation simplifiée du plateau pour l'historique.
        Chaque pièce est représentée par son type et sa couleur.
        Args:
            board (list): Plateau actuel
        Returns:
            str: Chaîne représentant l'état du plateau
        """
        fen_rows = []
        for row in board:
            fen_row = ""
            for piece in row:
                if piece == 0:
                    fen_row += "1"  # Case vide
                else:
                    symbol = piece.type[0]  # Première lettre du type de pièce
                    symbol = symbol.upper() if piece.color == White else symbol.lower()
                    fen_row += symbol
            fen_rows.append(fen_row)
        return "/".join(fen_rows)

    def update_window(self):
        """
        Met à jour l'affichage du plateau et des pièces, ainsi que les mouvements disponibles.
        """
        self.board.draw_Board()
        self.board.draw_pieces()
        self.draw_available_moves()
        pygame.display.update()

    def reset(self):
        """
        Réinitialise la partie à son état initial.
        """
        self.board = newBoard(Width, Height, Rows, Cols, self.square, self.win)
        self.selected = None
        self.turn = White
        self.valid_moves = []
        self.black_pieces_left = 16
        self.white_pieces_left = 16
        self.history_pos = {}
        self.history_moves = ""

    def check_game(self):
        """
        Vérifie si la partie est terminée (échec et mat ou match nul)
        Returns:
            bool: True si la partie est terminée, False sinon
        """
        if self.checkmate(self.board.Board)[0]:
            winner = "Black" if self.turn == White else "White"
            print(f"{winner} wins")
            return True
        elif self.draw()[0]:
            print("Draw by", self.draw()[1])
            return True
        return False

    def enemies_moves(self, piece, board):
        """
        Retourne toutes les positions attaquées par les pièces ennemies.
        Args:
            piece: Pièce dont on calcule les positions attaquées par l'ennemi
            board: Plateau actuel
        Returns:
            list: Liste des positions attaquées
        """
        enemies_moves = []
        for r in range(len(board)):
            for c in range(len(board[r])):
                p = board[r][c]
                if p != 0 and p.color != piece.color:
                    moves = p.get_available_moves(r, c, board)
                    enemies_moves.extend(moves)
        return enemies_moves

    def get_King_pos(self, board):
        """
        Retourne la position du roi du joueur dont c'est le tour.
        """
        for r in range(len(board)):
            for c in range(len(board[r])):
                p = board[r][c]
                if p != 0 and p.type == "King" and p.color == self.turn:
                    return (r, c)

    def simulate_move(self, piece, row, col):
        """
        Simule un mouvement et vérifie s'il met le roi en échec.
        Retourne False si le roi est en échec après le mouvement.
        """
        piece_row, piece_col = piece.row, piece.col
        save_piece = self.board.Board[row][col]

        # Échanger les positions
        self.board.Board[piece.row][piece.col], self.board.Board[row][col] = save_piece, piece

        king_pos = self.get_King_pos(self.board.Board)
        if king_pos in self.enemies_moves(piece, self.board.Board):
            # Revert move si échec
            self.board.Board[piece_row][piece_col] = piece
            self.board.Board[row][col] = save_piece
            piece.row, piece.col = piece_row, piece_col
            return False

        # Revert move après test si pas échec
        self.board.Board[piece_row][piece_col] = piece
        self.board.Board[row][col] = save_piece
        piece.row, piece.col = piece_row, piece_col
        return True

    def possible_moves(self, board):
        """
        Retourne toutes les positions possibles pour le joueur actuel sans mettre son roi en échec.
        """
        moves = []
        for r in range(len(board)):
            for c in range(len(board[r])):
                p = board[r][c]
                if p != 0 and p.color == self.turn:
                    for move in p.get_available_moves(r, c, board):
                        if self.simulate_move(p, move[0], move[1]):
                            moves.append(move)
        return moves

    def checkmate(self, board):
        """
        Vérifie si c'est échec et mat.
        Returns:
            tuple(bool, str): True si échec et mat, False sinon
        """
        king_pos = self.get_King_pos(board)
        king_piece = self.board.get_piece(*king_pos)
        enemies = set(self.enemies_moves(king_piece, board))
        legal = self.possible_moves(board)
        if len(legal) == 0 and king_pos in enemies:
            return (True, "Checkmate")
        return (False, "Checkmate")

    def draw(self):
        """
        Vérifie si c'est une situation de match nul (pat, règle des 50 coups, répétition).
        Returns:
            tuple(bool, str)
        """
        king_pos = self.get_King_pos(self.board.Board)
        king_piece = self.board.get_piece(*king_pos)
        enemies = set(self.enemies_moves(king_piece, self.board.Board))
        legal = self.possible_moves(self.board.Board)

        if len(legal) == 0 and king_pos not in enemies:
            return (True, "Stalemate")
        elif self.board.rules_50_move // 2 >= 50:
            return (True, "50 moves rule")
        elif 3 in self.history_pos.values():
            return (True, "Repetition")
        return (False, "Draw")

    def change_turn(self):
        """
        Change le tour du joueur.
        """
        self.turn = Black if self.turn == White else White
        #self.rotate_board()

    def rotate_board(self):
        """
        Fait tourner une matrice de 180°.
        Returns : 
            list[list] : nouvelle matrice tournée de 180°
        """
        self.board.Board = [row[::-1] for row in self.board.Board[::-1]]


    def _move(self, row, col):
        """
        Effectue le déplacement d'une pièce sélectionnée si valide.
        Met à jour le plateau, l'historique et le tour.
        """
        piece = self.board.get_piece(row, col)
        if self.selected and (row, col) in self.valid_moves:
            if piece == 0 or piece.color != self.selected.color:
                if self.simulate_move(self.selected, row, col):
                    self.remove(piece, row, col)
                    self.board.move(self.selected, row, col)
                    self.add_position(self.get_fen(self.board.Board))  # ajoute la position après le coup
                    # Réinitialiser la sélection et les mouvements valides
                    self.selected = None
                    self.valid_moves = []
                    self.change_turn()
                    return True
        return False

    def select(self, row, col):
        """
        Sélectionne une pièce et calcule ses mouvements valides.
        Si un coup est déjà joué, le sélectionne ou désélectionne la pièce.
        """
        piece = self.board.get_piece(row, col)
        if self.selected:
            if self._move(row, col):
                return  # le coup a été joué, ne rien recalculer
            else:
                self.selected = None  # si déplacement invalide, désélection
                self.valid_moves = []

        if piece != 0 and piece.color == self.turn:
            self.selected = piece
            self.valid_moves = piece.get_available_moves(row, col, self.board.Board)

    def remove(self, piece, row, col):
        """
        Supprime une pièce capturée et met à jour le compteur de pièces restantes.
        """
        if piece != 0:
            self.board.Board[row][col] = 0
            if piece.color == White:
                self.white_pieces_left -= 1
            else:
                self.black_pieces_left -= 1

    def draw_available_moves(self):
        """
        Affiche les mouvements valides d'une pièce sélectionnée.
        """
        for pos in self.valid_moves:
            row, col = pos
            pygame.draw.circle(
                self.win,
                Grey,
                (col * self.square + self.square // 2, row * self.square + self.square // 2),
                self.square // 8
            )
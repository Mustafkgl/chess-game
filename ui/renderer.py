"""
Pygame-based rendering for the chess game.
"""
import pygame
import os
from typing import Optional, Tuple

from models.game import Game, GameState
from models.piece import Piece
from utils.constants import (
    BOARD_SIZE, SQUARE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT,
    WHITE_SQUARE, BLACK_SQUARE, HIGHLIGHT_COLOR, VALID_MOVE_COLOR,
    CHECK_COLOR, TEXT_COLOR, BG_COLOR, PieceColor, PieceType
)


class ChessRenderer:
    """
    Handles all rendering for the chess game using Pygame.

    Uses simple shapes and text to represent pieces if images are not available.
    """

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the renderer.

        Args:
            screen: The Pygame surface to render to
        """
        self._screen = screen
        self._piece_images = {}
        self._load_piece_images()

        # Initialize fonts
        pygame.font.init()
        self._font_large = pygame.font.Font(None, 48)
        self._font_medium = pygame.font.Font(None, 36)
        self._font_small = pygame.font.Font(None, 24)

    def _load_piece_images(self):
        """
        Load piece images from the assets folder.

        If images don't exist, pieces will be rendered as shapes and text.
        """
        assets_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')

        piece_files = {
            (PieceColor.WHITE, PieceType.PAWN): 'white_pawn.png',
            (PieceColor.WHITE, PieceType.ROOK): 'white_rook.png',
            (PieceColor.WHITE, PieceType.KNIGHT): 'white_knight.png',
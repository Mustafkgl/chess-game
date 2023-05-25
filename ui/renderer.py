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
            (PieceColor.WHITE, PieceType.BISHOP): 'white_bishop.png',
            (PieceColor.WHITE, PieceType.QUEEN): 'white_queen.png',
            (PieceColor.WHITE, PieceType.KING): 'white_king.png',
            (PieceColor.BLACK, PieceType.PAWN): 'black_pawn.png',
            (PieceColor.BLACK, PieceType.ROOK): 'black_rook.png',
            (PieceColor.BLACK, PieceType.KNIGHT): 'black_knight.png',
            (PieceColor.BLACK, PieceType.BISHOP): 'black_bishop.png',
            (PieceColor.BLACK, PieceType.QUEEN): 'black_queen.png',
            (PieceColor.BLACK, PieceType.KING): 'black_king.png',
        }

        for (color, piece_type), filename in piece_files.items():
            filepath = os.path.join(assets_path, filename)
            if os.path.exists(filepath):
                try:
                    image = pygame.image.load(filepath)
                    image = pygame.transform.scale(image, (SQUARE_SIZE - 10, SQUARE_SIZE - 10))
                    self._piece_images[(color, piece_type)] = image
                except pygame.error:
                    pass  # Will use fallback rendering

    def render(self, game: Game):
        """
        Render the complete game state.

        Args:
            game: The game instance to render
        """
        self._screen.fill(BG_COLOR)
        self._draw_board(game)
        self._draw_pieces(game)
        self._draw_highlights(game)
        self._draw_ui(game)

    def _draw_board(self, game: Game):
        """Draw the chess board squares."""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                # Determine square color
                is_light = (row + col) % 2 == 0
                color = WHITE_SQUARE if is_light else BLACK_SQUARE

                # Draw square
                x = col * SQUARE_SIZE
                y = row * SQUARE_SIZE
                pygame.draw.rect(self._screen, color, (x, y, SQUARE_SIZE, SQUARE_SIZE))

                # Draw coordinates on the edges
                if col == 0:
                    # Draw row numbers
                    text = self._font_small.render(str(8 - row), True, TEXT_COLOR)
                    self._screen.blit(text, (x + 5, y + 5))
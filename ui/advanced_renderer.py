"""
Advanced renderer with smooth animations, gradients, and modern UI.
"""
import pygame
import os
import math
from typing import Optional, Tuple

from models.game import Game, GameState
from models.piece import Piece
from ui.animations import AnimationManager, EasingFunctions
from utils.constants import (
    BOARD_SIZE, SQUARE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT,
    CAPTURED_PANEL_WIDTH, PieceColor, PieceType
)


class ModernChessRenderer:
    """
    Advanced chess renderer with modern UI and smooth animations.
    """

    # Modern color scheme
    COLORS = {
        'light_square': (240, 217, 181),
        'dark_square': (181, 136, 99),
        'light_square_highlight': (255, 235, 205),
        'dark_square_highlight': (205, 170, 125),
        'selected': (186, 202, 68),
        'valid_move': (100, 150, 100),
        'capture_move': (200, 100, 100),
        'check': (220, 50, 50),
        'last_move': (205, 210, 106),
        'bg_primary': (48, 46, 43),
        'bg_secondary': (34, 32, 30),
        'text_primary': (255, 255, 255),
        'text_secondary': (180, 180, 180),
        'accent': (120, 180, 120),
        'button_hover': (70, 68, 65),
    }

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the advanced renderer.

        Args:
            screen: The Pygame surface to render to
        """
        self._screen = screen
        self._piece_images = {}
        self._load_piece_images()

        # Initialize fonts - use system fonts for Unicode support
        pygame.font.init()

        # Try to find a font that supports Unicode chess pieces
        # Common fonts on Linux that support chess symbols
        font_candidates = [
            'Noto Sans',           # Best Unicode support
            'DejaVu Sans',         # Good fallback
            'Liberation Sans',     # Common on Linux
            'FreeSans',           # Free font
            'Arial Unicode MS',   # Windows
            'Segoe UI Symbol'     # Windows symbols
        ]

        unicode_font_name = None
        for font_name in font_candidates:
            if pygame.font.match_font(font_name):
                unicode_font_name = font_name
                print(f"Using font: {font_name} for chess pieces")
                break

        # Create fonts - USE BOLD for maximum visibility
        if unicode_font_name:
            try:
                self._font_large = pygame.font.SysFont(unicode_font_name, 56, bold=True)
                self._font_medium = pygame.font.SysFont(unicode_font_name, 72, bold=True)  # HUGE and BOLD!
                self._font_small = pygame.font.SysFont(unicode_font_name, 24, bold=False)
                print(f"Using {unicode_font_name} - Chess piece font: 72px BOLD")
            except Exception as e:
                print(f"Failed to create SysFont: {e}")
                self._font_large = pygame.font.Font(None, 56)
                self._font_medium = pygame.font.Font(None, 72)
                self._font_small = pygame.font.Font(None, 24)
        else:
            print("No font found, using pygame default")
            self._font_large = pygame.font.Font(None, 56)
            self._font_medium = pygame.font.Font(None, 72)
            self._font_small = pygame.font.Font(None, 24)

        # Animation manager
        self._anim_manager = AnimationManager()

        # Hover state
        self._hover_square: Optional[Tuple[int, int]] = None
        self._last_move: Optional[Tuple[Tuple[int, int], Tuple[int, int]]] = None

        # UI Buttons
        self._buttons = self._create_buttons()
        self._hovered_button = None

        # Pre-render surfaces for performance
        self._board_surface = None
        self._render_board_surface()

    def _create_buttons(self):
        """Create UI buttons for game controls."""
        ui_y = BOARD_SIZE * SQUARE_SIZE
        buttons = {
            'easy': {'rect': pygame.Rect(420, ui_y + 10, 50, 30), 'text': 'Easy', 'action': 'difficulty_easy'},
            'medium': {'rect': pygame.Rect(480, ui_y + 10, 70, 30), 'text': 'Medium', 'action': 'difficulty_medium'},
            'hard': {'rect': pygame.Rect(560, ui_y + 10, 50, 30), 'text': 'Hard', 'action': 'difficulty_hard'},
            'reset': {'rect': pygame.Rect(420, ui_y + 50, 60, 30), 'text': 'Reset', 'action': 'reset'},
            'flip': {'rect': pygame.Rect(490, ui_y + 50, 120, 30), 'text': 'Flip Board', 'action': 'flip'},
        }
        return buttons

    def _load_piece_images(self):
        """Load piece images from the assets folder."""
        assets_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')

        piece_files = {
            (PieceColor.WHITE, PieceType.PAWN): 'white_pawn.png',
            (PieceColor.WHITE, PieceType.ROOK): 'white_rook.png',
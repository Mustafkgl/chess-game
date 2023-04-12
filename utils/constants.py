"""
Constants and configurations for the Chess game.
"""
from enum import Enum

# Board dimensions
BOARD_SIZE = 8
SQUARE_SIZE = 80
CAPTURED_PANEL_WIDTH = 200  # Space for captured pieces on the right
WINDOW_WIDTH = BOARD_SIZE * SQUARE_SIZE + CAPTURED_PANEL_WIDTH
WINDOW_HEIGHT = BOARD_SIZE * SQUARE_SIZE + 100  # Extra space for UI elements

# Colors (RGB)
WHITE_SQUARE = (240, 217, 181)
BLACK_SQUARE = (181, 136, 99)
HIGHLIGHT_COLOR = (186, 202, 68, 128)  # Semi-transparent yellow for selected piece
VALID_MOVE_COLOR = (130, 151, 105, 128)  # Semi-transparent green for valid moves
CHECK_COLOR = (255, 0, 0, 100)  # Semi-transparent red for check
TEXT_COLOR = (50, 50, 50)
BG_COLOR = (48, 46, 43)

# FPS
FPS = 60

# Piece colors
class PieceColor(Enum):
    """Enum for piece colors."""
    WHITE = "white"
    BLACK = "black"

    def opposite(self):
        """Return the opposite color."""
        return PieceColor.BLACK if self == PieceColor.WHITE else PieceColor.WHITE


# Piece types
class PieceType(Enum):
    """Enum for piece types."""
    PAWN = "pawn"
    ROOK = "rook"
    KNIGHT = "knight"
    BISHOP = "bishop"
    QUEEN = "queen"
    KING = "king"


# Difficulty levels
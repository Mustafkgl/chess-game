"""
Chess board implementation with move validation and game logic.
"""
from typing import List, Tuple, Optional
import copy

from .piece import Piece
from .pieces import Pawn, Rook, Knight, Bishop, Queen, King
from utils.constants import PieceColor, PieceType, BOARD_SIZE


class Board:
    """
    Represents the chess board and manages game state.

    Handles piece placement, move validation, check detection, and special moves.
    """

    def __init__(self):
        """Initialize the chess board with pieces in starting positions."""
        self._grid: List[List[Optional[Piece]]] = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self._captured_pieces: List[Piece] = []
        self._en_passant_target: Optional[Tuple[int, int]] = None
        self._move_history: List[dict] = []
        self._initialize_pieces()

    def _initialize_pieces(self):
        """Set up the initial board configuration."""
        # Black pieces (top of board)
        self._grid[0][0] = Rook(PieceColor.BLACK, (0, 0))
        self._grid[0][1] = Knight(PieceColor.BLACK, (0, 1))
        self._grid[0][2] = Bishop(PieceColor.BLACK, (0, 2))
        self._grid[0][3] = Queen(PieceColor.BLACK, (0, 3))
        self._grid[0][4] = King(PieceColor.BLACK, (0, 4))
        self._grid[0][5] = Bishop(PieceColor.BLACK, (0, 5))
        self._grid[0][6] = Knight(PieceColor.BLACK, (0, 6))
        self._grid[0][7] = Rook(PieceColor.BLACK, (0, 7))

        for col in range(BOARD_SIZE):
            self._grid[1][col] = Pawn(PieceColor.BLACK, (1, col))

        # White pieces (bottom of board)
        self._grid[7][0] = Rook(PieceColor.WHITE, (7, 0))
        self._grid[7][1] = Knight(PieceColor.WHITE, (7, 1))
        self._grid[7][2] = Bishop(PieceColor.WHITE, (7, 2))
        self._grid[7][3] = Queen(PieceColor.WHITE, (7, 3))
        self._grid[7][4] = King(PieceColor.WHITE, (7, 4))
        self._grid[7][5] = Bishop(PieceColor.WHITE, (7, 5))
        self._grid[7][6] = Knight(PieceColor.WHITE, (7, 6))
        self._grid[7][7] = Rook(PieceColor.WHITE, (7, 7))

        for col in range(BOARD_SIZE):
            self._grid[6][col] = Pawn(PieceColor.WHITE, (6, col))

    def get_piece(self, row: int, col: int) -> Optional[Piece]:
        """
        Get the piece at the specified position.

        Args:
            row: Row index
            col: Column index

        Returns:
            The piece at the position, or None if empty
        """
        if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
            return self._grid[row][col]
        return None

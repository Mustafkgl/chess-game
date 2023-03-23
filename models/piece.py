"""
Abstract base class for chess pieces.
"""
from abc import ABC, abstractmethod
from typing import List, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from .board import Board

from utils.constants import PieceColor, PieceType


class Piece(ABC):
    """
    Abstract base class for all chess pieces.

    All concrete piece classes must implement the get_valid_moves method.
    """

    def __init__(self, color: PieceColor, position: Tuple[int, int], piece_type: PieceType):
        """
        Initialize a chess piece.

        Args:
            color: The color of the piece (WHITE or BLACK)
            position: Tuple of (row, col) representing the piece's position
            piece_type: The type of piece (PAWN, ROOK, etc.)
        """
        self._color = color
        self._position = position
        self._piece_type = piece_type
        self._has_moved = False

    @property
    def color(self) -> PieceColor:
        """Get the piece color."""
        return self._color

    @property
    def position(self) -> Tuple[int, int]:
        """Get the piece position."""
        return self._position

    @position.setter
    def position(self, value: Tuple[int, int]):
        """Set the piece position."""
        self._position = value
        self._has_moved = True

    @property
    def piece_type(self) -> PieceType:
        """Get the piece type."""
        return self._piece_type

    @property
    def has_moved(self) -> bool:
        """Check if the piece has moved."""
        return self._has_moved

    @has_moved.setter
    def has_moved(self, value: bool):
        """Set the has_moved flag."""
        self._has_moved = value

    @abstractmethod
    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """
        Calculate all valid moves for this piece.

        This method must be implemented by all concrete piece classes.
        It should return all legal moves according to chess rules, but does NOT
        need to filter out moves that would put the king in check (the Board
        class handles that).

        Args:
            board: The current board state

        Returns:
            List of valid (row, col) positions this piece can move to
        """
        pass

    def _is_valid_position(self, row: int, col: int) -> bool:
        """
        Check if a position is within the board bounds.

        Args:
            row: Row index
            col: Column index

        Returns:
            True if position is valid, False otherwise
        """
        return 0 <= row < 8 and 0 <= col < 8

    def _can_capture(self, board: 'Board', row: int, col: int) -> bool:
        """
        Check if this piece can capture at the given position.

        Args:
            board: The current board state
            row: Target row
            col: Target column

        Returns:
            True if there's an enemy piece at this position
        """
        target_piece = board.get_piece(row, col)
        return target_piece is not None and target_piece.color != self.color

    def _is_square_empty(self, board: 'Board', row: int, col: int) -> bool:
        """
        Check if a square is empty.

        Args:
            board: The current board state
            row: Target row
            col: Target column

        Returns:
            True if square is empty
        """
        return board.get_piece(row, col) is None

    def __repr__(self) -> str:
        """String representation of the piece."""
        color_str = "W" if self.color == PieceColor.WHITE else "B"
        piece_symbols = {
            PieceType.PAWN: "P",
            PieceType.ROOK: "R",
            PieceType.KNIGHT: "N",
            PieceType.BISHOP: "B",
            PieceType.QUEEN: "Q",
            PieceType.KING: "K"
        }
        return f"{color_str}{piece_symbols[self.piece_type]}"

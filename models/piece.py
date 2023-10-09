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
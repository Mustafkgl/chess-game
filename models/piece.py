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
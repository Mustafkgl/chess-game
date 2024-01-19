"""
AI engine for chess using Minimax algorithm with Alpha-Beta pruning.
"""
import random
from typing import Tuple, Optional, List
import sys

from models.board import Board
from models.piece import Piece
from utils.constants import PieceColor, PieceType, Difficulty, PIECE_VALUES, POSITION_TABLES


class ChessAI:
    """
    Chess AI engine implementing Minimax with Alpha-Beta pruning.

    The AI evaluates board positions and selects the best move based on
    material advantage and positional play.
    """

    def __init__(self, color: PieceColor, difficulty: Difficulty = Difficulty.MEDIUM):
        """
        Initialize the chess AI.

        Args:
            color: The color this AI plays as
            difficulty: The difficulty level (affects search depth)
        """
        self._color = color
        self._difficulty = difficulty
        self._nodes_evaluated = 0

    @property
    def color(self) -> PieceColor:
        """Get the AI's color."""
        return self._color

    @property
    def difficulty(self) -> Difficulty:
        """Get the current difficulty level."""
        return self._difficulty

    @difficulty.setter
    def difficulty(self, value: Difficulty):
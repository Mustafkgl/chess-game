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
        """Set the difficulty level."""
        self._difficulty = value

    def get_best_move(self, board: Board) -> Optional[Tuple[Tuple[int, int], Tuple[int, int]]]:
        """
        Calculate and return the best move for the current position.

        Args:
            board: The current board state

        Returns:
            Tuple of (from_pos, to_pos) representing the best move, or None if no moves available
        """
        self._nodes_evaluated = 0

        # Get search depth based on difficulty
        depth = self._difficulty.value

        # For easy difficulty, sometimes make random moves
        if self._difficulty == Difficulty.EASY and random.random() < 0.3:
            return self._get_random_move(board)

        # Get all possible moves
        all_moves = self._get_all_possible_moves(board, self._color)
        if not all_moves:
            return None

        best_move = None
        best_value = -sys.maxsize

        # Implement Alpha-Beta pruning
        alpha = -sys.maxsize
        beta = sys.maxsize

        # Shuffle moves to add variety
        random.shuffle(all_moves)

        for piece, move in all_moves:
            # Make the move on a copy of the board
            board_copy = board.clone()
            piece_copy = board_copy.get_piece(*piece.position)
            board_copy.move_piece(piece_copy.position, move)

            # Evaluate the position
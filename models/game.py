"""
Game flow management for chess.
"""
from typing import Optional, Tuple
from enum import Enum

from .board import Board
from .piece import Piece
from ai.engine import ChessAI
from utils.constants import PieceColor, PieceType, Difficulty


class GameState(Enum):
    """Enum for game states."""
    PLAYING = "playing"
    CHECK = "check"
    CHECKMATE = "checkmate"
    STALEMATE = "stalemate"
    PAUSED = "paused"


class Game:
    """
    Manages the chess game flow.

    Handles turns, move execution, game state, and AI opponent.
    """

    def __init__(self, player_color: PieceColor = PieceColor.WHITE,
                 ai_difficulty: Difficulty = Difficulty.MEDIUM):
        """
        Initialize a new game.

        Args:
            player_color: The color the human player will play as
            ai_difficulty: The difficulty level of the AI opponent
        """
        self._board = Board()
        self._player_color = player_color
        self._ai_color = player_color.opposite()
        self._ai = ChessAI(self._ai_color, ai_difficulty)
        self._current_turn = PieceColor.WHITE  # White always starts
        self._selected_piece: Optional[Piece] = None
        self._valid_moves: list = []
        self._game_state = GameState.PLAYING
        self._move_count = 0

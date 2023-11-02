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

    @property
    def board(self) -> Board:
        """Get the game board."""
        return self._board

    @property
    def current_turn(self) -> PieceColor:
        """Get the current turn color."""
        return self._current_turn

    @property
    def player_color(self) -> PieceColor:
        """Get the player's color."""
        return self._player_color

    @property
    def ai_color(self) -> PieceColor:
        """Get the AI's color."""
        return self._ai_color

    @property
    def selected_piece(self) -> Optional[Piece]:
        """Get the currently selected piece."""
        return self._selected_piece

    @property
    def valid_moves(self) -> list:
        """Get valid moves for the selected piece."""
        return self._valid_moves

    @property
    def game_state(self) -> GameState:
        """Get the current game state."""
        return self._game_state

    @property
    def ai(self) -> ChessAI:
        """Get the AI instance."""
        return self._ai

    @property
    def move_count(self) -> int:
        """Get the number of moves made."""
        return self._move_count

    def is_player_turn(self) -> bool:
        """Check if it's the player's turn."""
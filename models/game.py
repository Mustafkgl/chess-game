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
        return self._current_turn == self._player_color

    def is_ai_turn(self) -> bool:
        """Check if it's the AI's turn."""
        return self._current_turn == self._ai_color

    def select_piece(self, row: int, col: int) -> bool:
        """
        Select a piece at the specified position.

        Args:
            row: Row index
            col: Column index

        Returns:
            True if a piece was selected, False otherwise
        """
        piece = self._board.get_piece(row, col)

        # Can only select pieces of the current turn's color
        if piece and piece.color == self._current_turn and self.is_player_turn():
            self._selected_piece = piece
            self._valid_moves = self._board.get_legal_moves(piece)
            return True

        return False

    def deselect_piece(self):
        """Deselect the currently selected piece."""
        self._selected_piece = None
        self._valid_moves = []

    def make_move(self, to_row: int, to_col: int,
                  promotion_type: Optional[PieceType] = None) -> bool:
        """
        Attempt to move the selected piece to the target position.

        Args:
            to_row: Target row
            to_col: Target column
            promotion_type: If pawn promotion, the piece type to promote to

        Returns:
            True if the move was successful, False otherwise
        """
        if not self._selected_piece:
            return False

        to_pos = (to_row, to_col)
        if to_pos not in self._valid_moves:
            return False

        # Execute the move
        from_pos = self._selected_piece.position
        success = self._board.move_piece(from_pos, to_pos, promotion_type)

        if success:
            self._move_count += 1
            self.deselect_piece()
            self._switch_turn()
            self._update_game_state()
            return True

        return False

    def make_ai_move(self) -> Optional[Tuple[Tuple[int, int], Tuple[int, int]]]:
        """
        Let the AI make a move.

        Returns:
            The move made as (from_pos, to_pos), or None if no move could be made
        """
        if not self.is_ai_turn() or self._game_state != GameState.PLAYING:
            return None

        best_move = self._ai.get_best_move(self._board)
        if not best_move:
            return None

        from_pos, to_pos = best_move

        # Check if this is a pawn promotion (AI always promotes to queen)
        piece = self._board.get_piece(*from_pos)
        promotion_type = None
        if piece and piece.piece_type == PieceType.PAWN:
            if (piece.color == PieceColor.WHITE and to_pos[0] == 0) or \
               (piece.color == PieceColor.BLACK and to_pos[0] == 7):
                promotion_type = PieceType.QUEEN

        success = self._board.move_piece(from_pos, to_pos, promotion_type)

        if success:
            self._move_count += 1
            self._switch_turn()
            self._update_game_state()
            return best_move

        return None

    def _switch_turn(self):
        """Switch to the next player's turn."""
        self._current_turn = self._current_turn.opposite()

    def _update_game_state(self):
        """Update the game state based on the current board position."""
        # Check for checkmate
        if self._board.is_checkmate(self._current_turn):
            self._game_state = GameState.CHECKMATE
            return

        # Check for stalemate
        if self._board.is_stalemate(self._current_turn):
            self._game_state = GameState.STALEMATE
            return

        # Check for check
        if self._board.is_king_in_check(self._current_turn):
            self._game_state = GameState.CHECK
            return

        # Normal playing state
        self._game_state = GameState.PLAYING

    def reset(self, player_color: Optional[PieceColor] = None,
              ai_difficulty: Optional[Difficulty] = None):
        """
        Reset the game to start a new game.

        Args:
            player_color: Optional new player color
            ai_difficulty: Optional new AI difficulty
        """
        if player_color:
            self._player_color = player_color
            self._ai_color = player_color.opposite()
            # Update AI engine's color
            self._ai._color = self._ai_color

        if ai_difficulty:
            self._ai.difficulty = ai_difficulty

        self._board = Board()
        self._current_turn = PieceColor.WHITE
        self._selected_piece = None
        self._valid_moves = []
        self._game_state = GameState.PLAYING
        self._move_count = 0

    def get_winner(self) -> Optional[PieceColor]:
        """
        Get the winner of the game.

        Returns:
            The color of the winner, or None if game is not over
        """
        if self._game_state == GameState.CHECKMATE:
            # The player who just moved is the winner
            return self._current_turn.opposite()
        return None

    def is_game_over(self) -> bool:
        """
        Check if the game is over.

        Returns:
            True if the game is over (checkmate or stalemate)
        """
        return self._game_state in (GameState.CHECKMATE, GameState.STALEMATE)

    def get_status_message(self) -> str:
        """
        Get a status message describing the current game state.

        Returns:
            A string describing the current state
        """
        if self._game_state == GameState.CHECKMATE:
            winner = self.get_winner()
            winner_str = "White" if winner == PieceColor.WHITE else "Black"
            return f"Checkmate! {winner_str} wins!"
        elif self._game_state == GameState.STALEMATE:
            return "Stalemate! It's a draw."
        elif self._game_state == GameState.CHECK:
            turn_str = "White" if self._current_turn == PieceColor.WHITE else "Black"
            return f"{turn_str} is in check!"
        else:
            turn_str = "White" if self._current_turn == PieceColor.WHITE else "Black"
            return f"{turn_str}'s turn"

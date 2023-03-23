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
            value = self._minimax(board_copy, depth - 1, alpha, beta, False)

            if value > best_value:
                best_value = value
                best_move = (piece.position, move)

            alpha = max(alpha, value)

        return best_move

    def _minimax(self, board: Board, depth: int, alpha: float, beta: float, maximizing: bool) -> float:
        """
        Minimax algorithm with alpha-beta pruning.

        Args:
            board: The current board state
            depth: Remaining search depth
            alpha: Alpha value for pruning
            beta: Beta value for pruning
            maximizing: True if maximizing player, False if minimizing

        Returns:
            The evaluated score for this position
        """
        self._nodes_evaluated += 1

        # Base case: depth reached or game over
        if depth == 0:
            return self._evaluate_board(board)

        current_color = self._color if maximizing else self._color.opposite()

        # Check for checkmate or stalemate
        if board.is_checkmate(current_color):
            return -20000 if maximizing else 20000
        if board.is_stalemate(current_color):
            return 0

        all_moves = self._get_all_possible_moves(board, current_color)
        if not all_moves:
            return 0

        if maximizing:
            max_eval = -sys.maxsize
            for piece, move in all_moves:
                board_copy = board.clone()
                piece_copy = board_copy.get_piece(*piece.position)
                board_copy.move_piece(piece_copy.position, move)

                eval_score = self._minimax(board_copy, depth - 1, alpha, beta, False)
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)

                if beta <= alpha:
                    break  # Beta cutoff

            return max_eval
        else:
            min_eval = sys.maxsize
            for piece, move in all_moves:
                board_copy = board.clone()
                piece_copy = board_copy.get_piece(*piece.position)
                board_copy.move_piece(piece_copy.position, move)

                eval_score = self._minimax(board_copy, depth - 1, alpha, beta, True)
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)

                if beta <= alpha:
                    break  # Alpha cutoff

            return min_eval

    def _evaluate_board(self, board: Board) -> float:
        """
        Evaluate the current board position.

        Higher scores favor the AI, lower scores favor the opponent.

        Args:
            board: The board to evaluate

        Returns:
            The evaluation score
        """
        score = 0

        # Evaluate all pieces
        for piece in board.get_all_pieces():
            piece_value = self._evaluate_piece(piece, board)

            if piece.color == self._color:
                score += piece_value
            else:
                score -= piece_value

        return score

    def _evaluate_piece(self, piece: Piece, board: Board) -> float:
        """
        Evaluate a single piece's value.

        Args:
            piece: The piece to evaluate
            board: The current board state

        Returns:
            The piece's value
        """
        # Base material value
        value = PIECE_VALUES[piece.piece_type]

        # Add positional bonus
        position_table = POSITION_TABLES[piece.piece_type]
        row, col = piece.position

        # Flip the position table for black pieces
        if piece.color == PieceColor.BLACK:
            row = 7 - row

        position_index = row * 8 + col
        value += position_table[position_index]

        # Bonus for piece mobility (number of legal moves)
        mobility_bonus = len(board.get_legal_moves(piece)) * 5
        value += mobility_bonus

        return value

    def _get_all_possible_moves(self, board: Board, color: PieceColor) -> List[Tuple[Piece, Tuple[int, int]]]:
        """
        Get all possible legal moves for a color.

        Args:
            board: The current board state
            color: The color to get moves for

        Returns:
            List of (piece, move) tuples
        """
        moves = []
        pieces = board.get_all_pieces(color)

        for piece in pieces:
            legal_moves = board.get_legal_moves(piece)
            for move in legal_moves:
                moves.append((piece, move))

        return moves

    def _get_random_move(self, board: Board) -> Optional[Tuple[Tuple[int, int], Tuple[int, int]]]:
        """
        Get a random legal move.

        Args:
            board: The current board state

        Returns:
            A random legal move, or None if no moves available
        """
        all_moves = self._get_all_possible_moves(board, self._color)
        if not all_moves:
            return None

        piece, move = random.choice(all_moves)
        return (piece.position, move)

    def get_nodes_evaluated(self) -> int:
        """
        Get the number of nodes evaluated in the last search.

        Returns:
            The number of nodes evaluated
        """
        return self._nodes_evaluated

"""
Concrete implementations of chess pieces.
"""
from typing import List, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from .board import Board

from .piece import Piece
from utils.constants import PieceColor, PieceType


class Pawn(Piece):
    """Pawn piece implementation."""

    def __init__(self, color: PieceColor, position: Tuple[int, int]):
        super().__init__(color, position, PieceType.PAWN)

    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """Get valid moves for the pawn."""
        moves = []
        row, col = self.position
        direction = -1 if self.color == PieceColor.WHITE else 1

        # Forward move
        new_row = row + direction
        if self._is_valid_position(new_row, col) and self._is_square_empty(board, new_row, col):
            moves.append((new_row, col))

            # Double move from starting position
            if not self.has_moved:
                double_row = row + 2 * direction
                if self._is_square_empty(board, double_row, col):
                    moves.append((double_row, col))

        # Diagonal captures
        for dc in [-1, 1]:
            new_col = col + dc
            if self._is_valid_position(new_row, new_col):
                if self._can_capture(board, new_row, new_col):
                    moves.append((new_row, new_col))
                # En passant
                elif board.en_passant_target == (new_row, new_col):
                    moves.append((new_row, new_col))

        return moves


class Rook(Piece):
    """Rook piece implementation."""

    def __init__(self, color: PieceColor, position: Tuple[int, int]):
        super().__init__(color, position, PieceType.ROOK)

    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """Get valid moves for the rook."""
        moves = []
        row, col = self.position

        # Horizontal and vertical directions
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for dr, dc in directions:
            for i in range(1, 8):
                new_row = row + dr * i
                new_col = col + dc * i

                if not self._is_valid_position(new_row, new_col):
                    break

                if self._is_square_empty(board, new_row, new_col):
                    moves.append((new_row, new_col))
                elif self._can_capture(board, new_row, new_col):
                    moves.append((new_row, new_col))
                    break
                else:
                    break

        return moves


class Knight(Piece):
    """Knight piece implementation."""

    def __init__(self, color: PieceColor, position: Tuple[int, int]):
        super().__init__(color, position, PieceType.KNIGHT)

    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """Get valid moves for the knight."""
        moves = []
        row, col = self.position

        # All possible L-shaped moves
        knight_moves = [
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1)
        ]

        for dr, dc in knight_moves:
            new_row = row + dr
            new_col = col + dc

            if self._is_valid_position(new_row, new_col):
                if self._is_square_empty(board, new_row, new_col) or \
                   self._can_capture(board, new_row, new_col):
                    moves.append((new_row, new_col))

        return moves


class Bishop(Piece):
    """Bishop piece implementation."""

    def __init__(self, color: PieceColor, position: Tuple[int, int]):
        super().__init__(color, position, PieceType.BISHOP)

    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """Get valid moves for the bishop."""
        moves = []
        row, col = self.position

        # Diagonal directions
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

        for dr, dc in directions:
            for i in range(1, 8):
                new_row = row + dr * i
                new_col = col + dc * i

                if not self._is_valid_position(new_row, new_col):
                    break

                if self._is_square_empty(board, new_row, new_col):
                    moves.append((new_row, new_col))
                elif self._can_capture(board, new_row, new_col):
                    moves.append((new_row, new_col))
                    break
                else:
                    break

        return moves


class Queen(Piece):
    """Queen piece implementation."""

    def __init__(self, color: PieceColor, position: Tuple[int, int]):
        super().__init__(color, position, PieceType.QUEEN)

    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """Get valid moves for the queen."""
        moves = []
        row, col = self.position

        # Combination of rook and bishop moves
        directions = [
            (0, 1), (0, -1), (1, 0), (-1, 0),  # Rook directions
            (1, 1), (1, -1), (-1, 1), (-1, -1)  # Bishop directions
        ]

        for dr, dc in directions:
            for i in range(1, 8):
                new_row = row + dr * i
                new_col = col + dc * i

                if not self._is_valid_position(new_row, new_col):
                    break

                if self._is_square_empty(board, new_row, new_col):
                    moves.append((new_row, new_col))
                elif self._can_capture(board, new_row, new_col):
                    moves.append((new_row, new_col))
                    break
                else:
                    break

        return moves


class King(Piece):
    """King piece implementation."""

    def __init__(self, color: PieceColor, position: Tuple[int, int]):
        super().__init__(color, position, PieceType.KING)

    def get_valid_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """Get valid moves for the king."""
        moves = []
        row, col = self.position

        # All adjacent squares (8 directions)
        directions = [
            (0, 1), (0, -1), (1, 0), (-1, 0),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]

        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc

            if self._is_valid_position(new_row, new_col):
                if self._is_square_empty(board, new_row, new_col) or \
                   self._can_capture(board, new_row, new_col):
                    moves.append((new_row, new_col))

        # Castling (only include basic checks, detailed validation in _can_castle methods)
        if not self.has_moved:
            # Kingside castling
            if self._can_castle_kingside(board):
                moves.append((row, col + 2))

            # Queenside castling
            if self._can_castle_queenside(board):
                moves.append((row, col - 2))

        return moves

    def _can_castle_kingside(self, board: 'Board') -> bool:
        """Check if kingside castling is possible (basic check only)."""
        row, col = self.position

        # Check if rook exists and hasn't moved
        rook = board.get_piece(row, 7)
        if rook is None or rook.piece_type != PieceType.ROOK or rook.has_moved:
            return False

        # Check if squares between king and rook are empty
        for c in range(col + 1, 7):
            if not self._is_square_empty(board, row, c):
                return False

        # Note: Check and attack validation will be done by get_legal_moves()
        return True

    def _can_castle_queenside(self, board: 'Board') -> bool:
        """Check if queenside castling is possible (basic check only)."""
        row, col = self.position

        # Check if rook exists and hasn't moved
        rook = board.get_piece(row, 0)
        if rook is None or rook.piece_type != PieceType.ROOK or rook.has_moved:
            return False

        # Check if squares between king and rook are empty
        for c in range(1, col):
            if not self._is_square_empty(board, row, c):
                return False

        # Note: Check and attack validation will be done by get_legal_moves()
        return True

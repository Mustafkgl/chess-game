"""
Chess board implementation with move validation and game logic.
"""
from typing import List, Tuple, Optional
import copy

from .piece import Piece
from .pieces import Pawn, Rook, Knight, Bishop, Queen, King
from utils.constants import PieceColor, PieceType, BOARD_SIZE


class Board:
    """
    Represents the chess board and manages game state.

    Handles piece placement, move validation, check detection, and special moves.
    """

    def __init__(self):
        """Initialize the chess board with pieces in starting positions."""
        self._grid: List[List[Optional[Piece]]] = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self._captured_pieces: List[Piece] = []
        self._en_passant_target: Optional[Tuple[int, int]] = None
        self._move_history: List[dict] = []
        self._initialize_pieces()

    def _initialize_pieces(self):
        """Set up the initial board configuration."""
        # Black pieces (top of board)
        self._grid[0][0] = Rook(PieceColor.BLACK, (0, 0))
        self._grid[0][1] = Knight(PieceColor.BLACK, (0, 1))
        self._grid[0][2] = Bishop(PieceColor.BLACK, (0, 2))
        self._grid[0][3] = Queen(PieceColor.BLACK, (0, 3))
        self._grid[0][4] = King(PieceColor.BLACK, (0, 4))
        self._grid[0][5] = Bishop(PieceColor.BLACK, (0, 5))
        self._grid[0][6] = Knight(PieceColor.BLACK, (0, 6))
        self._grid[0][7] = Rook(PieceColor.BLACK, (0, 7))

        for col in range(BOARD_SIZE):
            self._grid[1][col] = Pawn(PieceColor.BLACK, (1, col))

        # White pieces (bottom of board)
        self._grid[7][0] = Rook(PieceColor.WHITE, (7, 0))
        self._grid[7][1] = Knight(PieceColor.WHITE, (7, 1))
        self._grid[7][2] = Bishop(PieceColor.WHITE, (7, 2))
        self._grid[7][3] = Queen(PieceColor.WHITE, (7, 3))
        self._grid[7][4] = King(PieceColor.WHITE, (7, 4))
        self._grid[7][5] = Bishop(PieceColor.WHITE, (7, 5))
        self._grid[7][6] = Knight(PieceColor.WHITE, (7, 6))
        self._grid[7][7] = Rook(PieceColor.WHITE, (7, 7))

        for col in range(BOARD_SIZE):
            self._grid[6][col] = Pawn(PieceColor.WHITE, (6, col))

    def get_piece(self, row: int, col: int) -> Optional[Piece]:
        """
        Get the piece at the specified position.

        Args:
            row: Row index
            col: Column index

        Returns:
            The piece at the position, or None if empty
        """
        if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
            return self._grid[row][col]
        return None

    def set_piece(self, row: int, col: int, piece: Optional[Piece]):
        """
        Set a piece at the specified position.

        Args:
            row: Row index
            col: Column index
            piece: The piece to place, or None to clear the square
        """
        self._grid[row][col] = piece
        if piece:
            # Update position without triggering has_moved flag
            piece._position = (row, col)

    @property
    def en_passant_target(self) -> Optional[Tuple[int, int]]:
        """Get the current en passant target square."""
        return self._en_passant_target

    @en_passant_target.setter
    def en_passant_target(self, value: Optional[Tuple[int, int]]):
        """Set the en passant target square."""
        self._en_passant_target = value

    def get_all_pieces(self, color: Optional[PieceColor] = None) -> List[Piece]:
        """
        Get all pieces on the board, optionally filtered by color.

        Args:
            color: If specified, only return pieces of this color

        Returns:
            List of pieces
        """
        pieces = []
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self._grid[row][col]
                if piece and (color is None or piece.color == color):
                    pieces.append(piece)
        return pieces

    def find_king(self, color: PieceColor) -> Optional[Tuple[int, int]]:
        """
        Find the position of the king of the specified color.

        Args:
            color: The color of the king to find

        Returns:
            The (row, col) position of the king, or None if not found
        """
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self._grid[row][col]
                if piece and piece.piece_type == PieceType.KING and piece.color == color:
                    return (row, col)
        return None

    def is_square_under_attack(self, row: int, col: int, defender_color: PieceColor) -> bool:
        """
        Check if a square is under attack by the opponent.

        Args:
            row: Row of the square
            col: Column of the square
            defender_color: Color of the piece defending this square

        Returns:
            True if the square is under attack
        """
        attacker_color = defender_color.opposite()
        enemy_pieces = self.get_all_pieces(attacker_color)

        for piece in enemy_pieces:
            # Get raw moves without check validation to avoid infinite recursion
            moves = self._get_piece_pseudo_legal_moves(piece)
            if (row, col) in moves:
                return True

        return False

    def _get_piece_pseudo_legal_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """
        Get pseudo-legal moves for a piece (doesn't check for king safety).

        This is used for attack detection to avoid infinite recursion.

        Args:
            piece: The piece to get moves for

        Returns:
            List of move positions
        """
        return piece.get_valid_moves(self)

    def is_king_in_check(self, color: PieceColor) -> bool:
        """
        Check if the king of the specified color is in check.

        Args:
            color: The color of the king to check

        Returns:
            True if the king is in check
        """
        king_pos = self.find_king(color)
        if not king_pos:
            return False

        return self.is_square_under_attack(king_pos[0], king_pos[1], color)

    def get_legal_moves(self, piece: Piece) -> List[Tuple[int, int]]:
        """
        Get all legal moves for a piece (filters out moves that would leave king in check).

        Args:
            piece: The piece to get moves for

        Returns:
            List of legal move positions
        """
        pseudo_legal_moves = piece.get_valid_moves(self)
        legal_moves = []

        for move in pseudo_legal_moves:
            # Simulate the move
            if self._is_move_legal(piece, move):
                legal_moves.append(move)

        return legal_moves

    def _is_move_legal(self, piece: Piece, target_pos: Tuple[int, int]) -> bool:
        """
        Check if a move is legal (doesn't leave king in check).

        Args:
            piece: The piece to move
            target_pos: The target position

        Returns:
            True if the move is legal
        """
        # Create a copy of the board and simulate the move
        original_pos = piece.position
        target_row, target_col = target_pos
        captured_piece = self.get_piece(target_row, target_col)

        # Make the move
        self.set_piece(original_pos[0], original_pos[1], None)
        self.set_piece(target_row, target_col, piece)

        # Check if king is in check after the move
        in_check = self.is_king_in_check(piece.color)

        # Undo the move
        self.set_piece(target_row, target_col, captured_piece)
        self.set_piece(original_pos[0], original_pos[1], piece)

        return not in_check

    def move_piece(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int],
                   promotion_type: Optional[PieceType] = None) -> bool:
        """
        Move a piece from one position to another.

        Args:
            from_pos: Starting position (row, col)
            to_pos: Target position (row, col)
            promotion_type: If pawn promotion, the piece type to promote to

        Returns:
            True if the move was successful, False otherwise
        """
        from_row, from_col = from_pos
        to_row, to_col = to_pos

        piece = self.get_piece(from_row, from_col)
        if not piece:
            return False

        # Check if the move is legal
        legal_moves = self.get_legal_moves(piece)
        if to_pos not in legal_moves:
            return False

        # Store move information for undo
        move_info = {
            'piece': piece,
            'from_pos': from_pos,
            'to_pos': to_pos,
            'captured': self.get_piece(to_row, to_col),
            'en_passant_target': self._en_passant_target,
            'piece_had_moved': piece.has_moved
        }

        # Handle en passant capture
        if piece.piece_type == PieceType.PAWN and to_pos == self._en_passant_target:
            # Capture the pawn that moved two squares
            capture_row = from_row
            captured_pawn = self.get_piece(capture_row, to_col)
            if captured_pawn:
                self._captured_pieces.append(captured_pawn)
                self.set_piece(capture_row, to_col, None)
                move_info['en_passant_capture'] = captured_pawn

        # Handle regular capture
        captured = self.get_piece(to_row, to_col)
        if captured:
            self._captured_pieces.append(captured)

        # Move the piece
        self.set_piece(from_row, from_col, None)
        self.set_piece(to_row, to_col, piece)
        piece.has_moved = True  # Mark piece as moved

        # Handle castling
        if piece.piece_type == PieceType.KING and abs(to_col - from_col) == 2:
            # Kingside or queenside castling
            if to_col > from_col:  # Kingside
                rook = self.get_piece(from_row, 7)
                self.set_piece(from_row, 7, None)
                self.set_piece(from_row, 5, rook)
                if rook:
                    rook.has_moved = True
                move_info['castling'] = 'kingside'
            else:  # Queenside
                rook = self.get_piece(from_row, 0)
                self.set_piece(from_row, 0, None)
                self.set_piece(from_row, 3, rook)
                if rook:
                    rook.has_moved = True
                move_info['castling'] = 'queenside'

        # Handle pawn promotion
        if piece.piece_type == PieceType.PAWN and (to_row == 0 or to_row == 7):
            promotion_type = promotion_type or PieceType.QUEEN
            promoted_piece = self._create_piece(promotion_type, piece.color, to_pos)
            promoted_piece.has_moved = True
            self.set_piece(to_row, to_col, promoted_piece)
            move_info['promotion'] = promotion_type

        # Update en passant target
        self._en_passant_target = None
        if piece.piece_type == PieceType.PAWN and abs(to_row - from_row) == 2:
            # Pawn moved two squares, set en passant target
            self._en_passant_target = ((from_row + to_row) // 2, from_col)

        self._move_history.append(move_info)
        return True

    def _create_piece(self, piece_type: PieceType, color: PieceColor,
                     position: Tuple[int, int]) -> Piece:
        """
        Factory method to create a piece of the specified type.

        Args:
            piece_type: The type of piece to create
            color: The color of the piece
            position: The position of the piece

        Returns:
            The created piece
        """
        piece_classes = {
            PieceType.PAWN: Pawn,
            PieceType.ROOK: Rook,
            PieceType.KNIGHT: Knight,
            PieceType.BISHOP: Bishop,
            PieceType.QUEEN: Queen,
            PieceType.KING: King
        }
        return piece_classes[piece_type](color, position)

    def is_checkmate(self, color: PieceColor) -> bool:
        """
        Check if the specified color is in checkmate.

        Args:
            color: The color to check

        Returns:
            True if the color is in checkmate
        """
        if not self.is_king_in_check(color):
            return False

        # Check if any piece has a legal move
        pieces = self.get_all_pieces(color)
        for piece in pieces:
            if len(self.get_legal_moves(piece)) > 0:
                return False

        return True

    def is_stalemate(self, color: PieceColor) -> bool:
        """
        Check if the specified color is in stalemate.

        Args:
            color: The color to check

        Returns:
            True if the color is in stalemate
        """
        if self.is_king_in_check(color):
            return False

        # Check if any piece has a legal move
        pieces = self.get_all_pieces(color)
        for piece in pieces:
            if len(self.get_legal_moves(piece)) > 0:
                return False

        return True

    def clone(self) -> 'Board':
        """
        Create a deep copy of the board.

        Returns:
            A new Board instance with the same state
        """
        return copy.deepcopy(self)

    def get_board_state(self) -> List[List[Optional[Piece]]]:
        """
        Get the current board state as a 2D list.

        Returns:
            The board grid
        """
        return self._grid

    def __repr__(self) -> str:
        """String representation of the board for debugging."""
        lines = []
        for row in range(BOARD_SIZE):
            line = f"{8 - row} "
            for col in range(BOARD_SIZE):
                piece = self._grid[row][col]
                if piece:
                    line += str(piece) + " "
                else:
                    line += ".  "
            lines.append(line)
        lines.append("  a  b  c  d  e  f  g  h")
        return "\n".join(lines)

"""
Pygame-based rendering for the chess game.
"""
import pygame
import os
from typing import Optional, Tuple

from models.game import Game, GameState
from models.piece import Piece
from utils.constants import (
    BOARD_SIZE, SQUARE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT,
    WHITE_SQUARE, BLACK_SQUARE, HIGHLIGHT_COLOR, VALID_MOVE_COLOR,
    CHECK_COLOR, TEXT_COLOR, BG_COLOR, PieceColor, PieceType
)


class ChessRenderer:
    """
    Handles all rendering for the chess game using Pygame.

    Uses simple shapes and text to represent pieces if images are not available.
    """

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the renderer.

        Args:
            screen: The Pygame surface to render to
        """
        self._screen = screen
        self._piece_images = {}
        self._load_piece_images()

        # Initialize fonts
        pygame.font.init()
        self._font_large = pygame.font.Font(None, 48)
        self._font_medium = pygame.font.Font(None, 36)
        self._font_small = pygame.font.Font(None, 24)

    def _load_piece_images(self):
        """
        Load piece images from the assets folder.

        If images don't exist, pieces will be rendered as shapes and text.
        """
        assets_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')

        piece_files = {
            (PieceColor.WHITE, PieceType.PAWN): 'white_pawn.png',
            (PieceColor.WHITE, PieceType.ROOK): 'white_rook.png',
            (PieceColor.WHITE, PieceType.KNIGHT): 'white_knight.png',
            (PieceColor.WHITE, PieceType.BISHOP): 'white_bishop.png',
            (PieceColor.WHITE, PieceType.QUEEN): 'white_queen.png',
            (PieceColor.WHITE, PieceType.KING): 'white_king.png',
            (PieceColor.BLACK, PieceType.PAWN): 'black_pawn.png',
            (PieceColor.BLACK, PieceType.ROOK): 'black_rook.png',
            (PieceColor.BLACK, PieceType.KNIGHT): 'black_knight.png',
            (PieceColor.BLACK, PieceType.BISHOP): 'black_bishop.png',
            (PieceColor.BLACK, PieceType.QUEEN): 'black_queen.png',
            (PieceColor.BLACK, PieceType.KING): 'black_king.png',
        }

        for (color, piece_type), filename in piece_files.items():
            filepath = os.path.join(assets_path, filename)
            if os.path.exists(filepath):
                try:
                    image = pygame.image.load(filepath)
                    image = pygame.transform.scale(image, (SQUARE_SIZE - 10, SQUARE_SIZE - 10))
                    self._piece_images[(color, piece_type)] = image
                except pygame.error:
                    pass  # Will use fallback rendering

    def render(self, game: Game):
        """
        Render the complete game state.

        Args:
            game: The game instance to render
        """
        self._screen.fill(BG_COLOR)
        self._draw_board(game)
        self._draw_pieces(game)
        self._draw_highlights(game)
        self._draw_ui(game)

    def _draw_board(self, game: Game):
        """Draw the chess board squares."""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                # Determine square color
                is_light = (row + col) % 2 == 0
                color = WHITE_SQUARE if is_light else BLACK_SQUARE

                # Draw square
                x = col * SQUARE_SIZE
                y = row * SQUARE_SIZE
                pygame.draw.rect(self._screen, color, (x, y, SQUARE_SIZE, SQUARE_SIZE))

                # Draw coordinates on the edges
                if col == 0:
                    # Draw row numbers
                    text = self._font_small.render(str(8 - row), True, TEXT_COLOR)
                    self._screen.blit(text, (x + 5, y + 5))

                if row == 7:
                    # Draw column letters
                    text = self._font_small.render(chr(97 + col), True, TEXT_COLOR)
                    self._screen.blit(text, (x + SQUARE_SIZE - 15, y + SQUARE_SIZE - 20))

    def _draw_pieces(self, game: Game):
        """Draw all pieces on the board."""
        board = game.board
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = board.get_piece(row, col)
                if piece:
                    self._draw_piece(piece, row, col)

    def _draw_piece(self, piece: Piece, row: int, col: int):
        """
        Draw a single piece.

        Args:
            piece: The piece to draw
            row: Row position
            col: Column position
        """
        x = col * SQUARE_SIZE
        y = row * SQUARE_SIZE

        # Try to use image if available
        image_key = (piece.color, piece.piece_type)
        if image_key in self._piece_images:
            image = self._piece_images[image_key]
            self._screen.blit(image, (x + 5, y + 5))
        else:
            # Fallback: draw using shapes and text
            self._draw_piece_fallback(piece, x, y)

    def _draw_piece_fallback(self, piece: Piece, x: int, y: int):
        """
        Draw a piece using simple shapes and text (fallback when images not available).

        Args:
            piece: The piece to draw
            x: X coordinate
            y: Y coordinate
        """
        # Determine colors
        piece_color = (255, 255, 255) if piece.color == PieceColor.WHITE else (50, 50, 50)
        outline_color = (0, 0, 0) if piece.color == PieceColor.WHITE else (255, 255, 255)

        # Draw circle as base
        center_x = x + SQUARE_SIZE // 2
        center_y = y + SQUARE_SIZE // 2
        radius = SQUARE_SIZE // 3

        pygame.draw.circle(self._screen, piece_color, (center_x, center_y), radius)
        pygame.draw.circle(self._screen, outline_color, (center_x, center_y), radius, 2)

        # Draw piece symbol
        symbols = {
            PieceType.PAWN: 'P',
            PieceType.ROOK: 'R',
            PieceType.KNIGHT: 'N',
            PieceType.BISHOP: 'B',
            PieceType.QUEEN: 'Q',
            PieceType.KING: 'K'
        }

        symbol = symbols[piece.piece_type]
        text_color = (0, 0, 0) if piece.color == PieceColor.WHITE else (255, 255, 255)
        text = self._font_medium.render(symbol, True, text_color)
        text_rect = text.get_rect(center=(center_x, center_y))
        self._screen.blit(text, text_rect)

    def _draw_highlights(self, game: Game):
        """Draw highlights for selected piece and valid moves."""
        # Highlight selected piece
        if game.selected_piece:
            row, col = game.selected_piece.position
            self._draw_highlight(row, col, HIGHLIGHT_COLOR)

            # Highlight valid moves
            for move_row, move_col in game.valid_moves:
                self._draw_valid_move_indicator(move_row, move_col)

        # Highlight king if in check
        if game.game_state == GameState.CHECK:
            king_pos = game.board.find_king(game.current_turn)
            if king_pos:
                self._draw_highlight(king_pos[0], king_pos[1], CHECK_COLOR)

    def _draw_highlight(self, row: int, col: int, color: Tuple[int, int, int, int]):
        """
        Draw a highlight on a square.

        Args:
            row: Row index
            col: Column index
            color: RGBA color tuple
        """
        x = col * SQUARE_SIZE
        y = row * SQUARE_SIZE

        # Create a transparent surface
        surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
        surface.fill(color)
        self._screen.blit(surface, (x, y))

    def _draw_valid_move_indicator(self, row: int, col: int):
        """
        Draw an indicator for a valid move square.

        Args:
            row: Row index
            col: Column index
        """
        x = col * SQUARE_SIZE
        y = row * SQUARE_SIZE
        center_x = x + SQUARE_SIZE // 2
        center_y = y + SQUARE_SIZE // 2

        # Draw a semi-transparent circle or square
        surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)

        # Check if there's a piece on this square (capture move)
        # For now, draw a circle for empty squares
        pygame.draw.circle(surface, VALID_MOVE_COLOR, (SQUARE_SIZE // 2, SQUARE_SIZE // 2), 12)

        self._screen.blit(surface, (x, y))

    def _draw_ui(self, game: Game):
        """
        Draw UI elements (status bar, buttons, etc.).

        Args:
            game: The game instance
        """
        # Draw status bar at the bottom
        ui_y = BOARD_SIZE * SQUARE_SIZE
        pygame.draw.rect(self._screen, (60, 60, 60), (0, ui_y, WINDOW_WIDTH, 100))

        # Draw status message
        status_msg = game.get_status_message()
        status_text = self._font_medium.render(status_msg, True, (255, 255, 255))
        self._screen.blit(status_text, (20, ui_y + 10))

        # Draw move count
        move_text = self._font_small.render(f"Move: {game.move_count}", True, (200, 200, 200))
        self._screen.blit(move_text, (20, ui_y + 50))

        # Draw difficulty level
        difficulty_text = self._font_small.render(
            f"AI Difficulty: {game.ai.difficulty.name}",
            True, (200, 200, 200)
        )
        self._screen.blit(difficulty_text, (20, ui_y + 70))

        # Draw player color
        player_str = "White" if game.player_color == PieceColor.WHITE else "Black"
        player_text = self._font_small.render(f"You play as: {player_str}", True, (200, 200, 200))
        self._screen.blit(player_text, (WINDOW_WIDTH - 200, ui_y + 50))

    def get_square_from_mouse(self, pos: Tuple[int, int]) -> Optional[Tuple[int, int]]:
        """
        Convert mouse position to board coordinates.

        Args:
            pos: Mouse position (x, y)

        Returns:
            (row, col) tuple, or None if outside board
        """
        x, y = pos

        # Check if within board bounds
        if x < 0 or x >= BOARD_SIZE * SQUARE_SIZE or y < 0 or y >= BOARD_SIZE * SQUARE_SIZE:
            return None

        col = x // SQUARE_SIZE
        row = y // SQUARE_SIZE

        return (row, col)

    def draw_game_over_overlay(self, game: Game):
        """
        Draw a game over overlay.

        Args:
            game: The game instance
        """
        if not game.is_game_over():
            return

        # Create semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self._screen.blit(overlay, (0, 0))

        # Draw game over message
        message = game.get_status_message()
        text = self._font_large.render(message, True, (255, 255, 255))
        text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
        self._screen.blit(text, text_rect)

        # Draw instruction to restart
        instruction = "Press R to restart or Q to quit"
        inst_text = self._font_small.render(instruction, True, (200, 200, 200))
        inst_rect = inst_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20))
        self._screen.blit(inst_text, inst_rect)

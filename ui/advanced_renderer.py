"""
Advanced renderer with smooth animations, gradients, and modern UI.
"""
import pygame
import os
import math
from typing import Optional, Tuple

from models.game import Game, GameState
from models.piece import Piece
from ui.animations import AnimationManager, EasingFunctions
from utils.constants import (
    BOARD_SIZE, SQUARE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT,
    CAPTURED_PANEL_WIDTH, PieceColor, PieceType
)


class ModernChessRenderer:
    """
    Advanced chess renderer with modern UI and smooth animations.
    """

    # Modern color scheme
    COLORS = {
        'light_square': (240, 217, 181),
        'dark_square': (181, 136, 99),
        'light_square_highlight': (255, 235, 205),
        'dark_square_highlight': (205, 170, 125),
        'selected': (186, 202, 68),
        'valid_move': (100, 150, 100),
        'capture_move': (200, 100, 100),
        'check': (220, 50, 50),
        'last_move': (205, 210, 106),
        'bg_primary': (48, 46, 43),
        'bg_secondary': (34, 32, 30),
        'text_primary': (255, 255, 255),
        'text_secondary': (180, 180, 180),
        'accent': (120, 180, 120),
        'button_hover': (70, 68, 65),
    }

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the advanced renderer.

        Args:
            screen: The Pygame surface to render to
        """
        self._screen = screen
        self._piece_images = {}
        self._load_piece_images()

        # Initialize fonts - use system fonts for Unicode support
        pygame.font.init()

        # Try to find a font that supports Unicode chess pieces
        # Common fonts on Linux that support chess symbols
        font_candidates = [
            'Noto Sans',           # Best Unicode support
            'DejaVu Sans',         # Good fallback
            'Liberation Sans',     # Common on Linux
            'FreeSans',           # Free font
            'Arial Unicode MS',   # Windows
            'Segoe UI Symbol'     # Windows symbols
        ]

        unicode_font_name = None
        for font_name in font_candidates:
            if pygame.font.match_font(font_name):
                unicode_font_name = font_name
                print(f"Using font: {font_name} for chess pieces")
                break

        # Create fonts - USE BOLD for maximum visibility
        if unicode_font_name:
            try:
                self._font_large = pygame.font.SysFont(unicode_font_name, 56, bold=True)
                self._font_medium = pygame.font.SysFont(unicode_font_name, 72, bold=True)  # HUGE and BOLD!
                self._font_small = pygame.font.SysFont(unicode_font_name, 24, bold=False)
                print(f"Using {unicode_font_name} - Chess piece font: 72px BOLD")
            except Exception as e:
                print(f"Failed to create SysFont: {e}")
                self._font_large = pygame.font.Font(None, 56)
                self._font_medium = pygame.font.Font(None, 72)
                self._font_small = pygame.font.Font(None, 24)
        else:
            print("No font found, using pygame default")
            self._font_large = pygame.font.Font(None, 56)
            self._font_medium = pygame.font.Font(None, 72)
            self._font_small = pygame.font.Font(None, 24)

        # Animation manager
        self._anim_manager = AnimationManager()

        # Hover state
        self._hover_square: Optional[Tuple[int, int]] = None
        self._last_move: Optional[Tuple[Tuple[int, int], Tuple[int, int]]] = None

        # UI Buttons
        self._buttons = self._create_buttons()
        self._hovered_button = None

        # Pre-render surfaces for performance
        self._board_surface = None
        self._render_board_surface()

    def _create_buttons(self):
        """Create UI buttons for game controls."""
        ui_y = BOARD_SIZE * SQUARE_SIZE
        buttons = {
            'easy': {'rect': pygame.Rect(420, ui_y + 10, 50, 30), 'text': 'Easy', 'action': 'difficulty_easy'},
            'medium': {'rect': pygame.Rect(480, ui_y + 10, 70, 30), 'text': 'Medium', 'action': 'difficulty_medium'},
            'hard': {'rect': pygame.Rect(560, ui_y + 10, 50, 30), 'text': 'Hard', 'action': 'difficulty_hard'},
            'reset': {'rect': pygame.Rect(420, ui_y + 50, 60, 30), 'text': 'Reset', 'action': 'reset'},
            'flip': {'rect': pygame.Rect(490, ui_y + 50, 120, 30), 'text': 'Flip Board', 'action': 'flip'},
        }
        return buttons

    def _load_piece_images(self):
        """Load piece images from the assets folder."""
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
                    image = pygame.transform.smoothscale(image, (SQUARE_SIZE - 10, SQUARE_SIZE - 10))
                    self._piece_images[(color, piece_type)] = image
                except pygame.error:
                    pass

    def _render_board_surface(self):
        """Pre-render the chess board to a surface for performance."""
        self._board_surface = pygame.Surface((BOARD_SIZE * SQUARE_SIZE, BOARD_SIZE * SQUARE_SIZE))

        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                is_light = (row + col) % 2 == 0
                base_color = self.COLORS['light_square'] if is_light else self.COLORS['dark_square']

                x = col * SQUARE_SIZE
                y = row * SQUARE_SIZE

                # Draw square with subtle gradient
                self._draw_gradient_rect(self._board_surface, x, y, SQUARE_SIZE, SQUARE_SIZE,
                                        base_color, self._darken_color(base_color, 0.95))

                # Draw coordinates
                if col == 0:
                    text = self._font_small.render(str(8 - row), True, (100, 90, 80))
                    self._board_surface.blit(text, (x + 3, y + 3))

                if row == 7:
                    text = self._font_small.render(chr(97 + col), True, (100, 90, 80))
                    self._board_surface.blit(text, (x + SQUARE_SIZE - 15, y + SQUARE_SIZE - 20))

    def update(self, dt: float):
        """
        Update animations.

        Args:
            dt: Delta time in seconds
        """
        self._anim_manager.update(dt)

    def render(self, game: Game, mouse_pos: Optional[Tuple[int, int]] = None):
        """
        Render the complete game state with animations.

        Args:
            game: The game instance to render
            mouse_pos: Optional mouse position for hover effects
        """
        # Update hover
        if mouse_pos:
            self._hover_square = self.get_square_from_mouse(mouse_pos)
            # Update button hover
            self._hovered_button = None
            for button_id, button in self._buttons.items():
                if button['rect'].collidepoint(mouse_pos):
                    self._hovered_button = button_id
                    break

        # Fill background
        self._screen.fill(self.COLORS['bg_primary'])

        # Draw board
        self._screen.blit(self._board_surface, (0, 0))

        # Draw highlights and effects
        self._draw_last_move_highlight(game)
        self._draw_hover_effect()
        self._draw_selected_highlight(game)
        self._draw_valid_moves(game)
        self._draw_check_highlight(game)

        # Draw pieces with animations
        self._draw_pieces_animated(game)

        # Draw particles
        self._anim_manager.particle_system.render(self._screen)

        # Draw captured pieces panel
        self._draw_captured_pieces(game)

        # Draw UI
        self._draw_modern_ui(game)

    def _draw_gradient_rect(self, surface: pygame.Surface, x: int, y: int, width: int, height: int,
                           color1: Tuple[int, int, int], color2: Tuple[int, int, int]):
        """Draw a rectangle with vertical gradient."""
        for i in range(height):
            ratio = i / height
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)

            pygame.draw.line(surface, (r, g, b), (x, y + i), (x + width, y + i))

    def _darken_color(self, color: Tuple[int, int, int], factor: float) -> Tuple[int, int, int]:
        """Darken a color by a factor."""
        return tuple(int(c * factor) for c in color)

    def _lighten_color(self, color: Tuple[int, int, int], factor: float) -> Tuple[int, int, int]:
        """Lighten a color by a factor."""
        return tuple(min(255, int(c * factor)) for c in color)

    def _draw_last_move_highlight(self, game: Game):
        """Highlight the last move made."""
        if self._last_move:
            from_pos, to_pos = self._last_move
            self._draw_square_highlight(from_pos[0], from_pos[1], self.COLORS['last_move'], 80)
            self._draw_square_highlight(to_pos[0], to_pos[1], self.COLORS['last_move'], 80)

    def _draw_hover_effect(self):
        """Draw hover effect on mouse square."""
        if self._hover_square:
            row, col = self._hover_square
            x = col * SQUARE_SIZE
            y = row * SQUARE_SIZE

            # Subtle glow effect
            glow_surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(glow_surface, (255, 255, 255, 30), (0, 0, SQUARE_SIZE, SQUARE_SIZE))
            pygame.draw.rect(glow_surface, (255, 255, 255, 60), (0, 0, SQUARE_SIZE, SQUARE_SIZE), 2)

            self._screen.blit(glow_surface, (x, y))

    def _draw_selected_highlight(self, game: Game):
        """Draw highlight for selected piece."""
        if game.selected_piece:
            row, col = game.selected_piece.position
            self._draw_square_highlight(row, col, self.COLORS['selected'], 120)

            # Animated pulse effect
            pulse = (math.sin(pygame.time.get_ticks() / 200) + 1) / 2
            glow_size = int(5 + pulse * 3)

            x = col * SQUARE_SIZE
            y = row * SQUARE_SIZE

            glow_surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(glow_surface, (*self.COLORS['selected'], int(60 + pulse * 40)),
                           (0, 0, SQUARE_SIZE, SQUARE_SIZE), glow_size)
            self._screen.blit(glow_surface, (x, y))

    def _draw_valid_moves(self, game: Game):
        """Draw indicators for valid moves with animations."""
        if game.selected_piece:
            board = game.board
            for move_row, move_col in game.valid_moves:
                x = move_col * SQUARE_SIZE + SQUARE_SIZE // 2
                y = move_row * SQUARE_SIZE + SQUARE_SIZE // 2

                # Check if it's a capture move
                target_piece = board.get_piece(move_row, move_col)
                is_capture = target_piece is not None

                if is_capture:
                    # Capture move: draw border
                    color = self.COLORS['capture_move']
                    pygame.draw.circle(self._screen, (*color, 180),
                                     (x, y), SQUARE_SIZE // 2 - 5, 4)
                else:
                    # Normal move: draw dot with pulse
                    pulse = (math.sin(pygame.time.get_ticks() / 300) + 1) / 4 + 0.5
                    radius = int(12 * pulse)
                    color = self.COLORS['valid_move']

                    # Draw shadow
                    pygame.draw.circle(self._screen, (0, 0, 0, 50),
                                     (x + 2, y + 2), radius)
                    # Draw dot
                    pygame.draw.circle(self._screen, (*color, 150),
                                     (x, y), radius)

    def _draw_check_highlight(self, game: Game):
        """Draw highlight if king is in check."""
        if game.game_state == GameState.CHECK:
            king_pos = game.board.find_king(game.current_turn)
            if king_pos:
                row, col = king_pos
                x = col * SQUARE_SIZE + SQUARE_SIZE // 2
                y = row * SQUARE_SIZE + SQUARE_SIZE // 2

                # Animated danger pulse
                pulse = (math.sin(pygame.time.get_ticks() / 200) + 1) / 2

                # Outer glow
                glow_surface = pygame.Surface((SQUARE_SIZE + 20, SQUARE_SIZE + 20), pygame.SRCALPHA)
                pygame.draw.circle(glow_surface, (*self.COLORS['check'], int(100 * pulse)),
                                 (SQUARE_SIZE // 2 + 10, SQUARE_SIZE // 2 + 10),
                                 SQUARE_SIZE // 2 + int(10 * pulse))

                self._screen.blit(glow_surface, (x - SQUARE_SIZE // 2 - 10, y - SQUARE_SIZE // 2 - 10))

                # Inner highlight
                self._draw_square_highlight(row, col, self.COLORS['check'], int(150 + 50 * pulse))

    def _draw_square_highlight(self, row: int, col: int, color: Tuple[int, int, int], alpha: int):
        """Draw a semi-transparent highlight on a square."""
        x = col * SQUARE_SIZE
        y = row * SQUARE_SIZE

        surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
        surface.fill((*color, alpha))
        self._screen.blit(surface, (x, y))

    def _draw_pieces_animated(self, game: Game):
        """Draw all pieces with animation support."""
        board = game.board

        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = board.get_piece(row, col)
                if piece:
                    # Get animated position if animating
                    piece_key = (row, col)
                    anim_pos = self._anim_manager.get_piece_position(piece_key)

                    if anim_pos:
                        x, y = anim_pos
                    else:
                        x = col * SQUARE_SIZE + 5
                        y = row * SQUARE_SIZE + 5

                    # Get scale animation
                    scale = self._anim_manager.get_piece_scale(piece_key)

                    self._draw_piece(piece, x, y, scale)

    def _draw_piece(self, piece: Piece, x: float, y: float, scale: float = 1.0):
        """
        Draw a single piece with optional scaling and shadows.

        Args:
            piece: The piece to draw
            x: X position (top-left)
            y: Y position (top-left)
            scale: Scale factor (1.0 = normal)
        """
        size = int((SQUARE_SIZE - 10) * scale)
        offset = int((SQUARE_SIZE - 10 - size) / 2)

        # Try to use image if available
        image_key = (piece.color, piece.piece_type)
        if image_key in self._piece_images:
            image = self._piece_images[image_key]

            if scale != 1.0:
                image = pygame.transform.smoothscale(image, (size, size))

            # Draw shadow
            shadow = pygame.Surface((size, size), pygame.SRCALPHA)
            shadow.fill((0, 0, 0, 80))
            self._screen.blit(shadow, (int(x + offset + 3), int(y + offset + 3)))

            # Draw piece
            self._screen.blit(image, (int(x + offset), int(y + offset)))
        else:
            # Fallback: modern 3D-style piece rendering
            self._draw_piece_modern_fallback(piece, int(x + offset), int(y + offset), size)

    def _draw_piece_modern_fallback(self, piece: Piece, x: int, y: int, size: int):
        """Draw piece using PROFESSIONAL SHAPES - looks like real chess pieces."""
        center_x = x + size // 2
        center_y = y + size // 2

        # Colors
        if piece.color == PieceColor.WHITE:
            fill_color = (255, 255, 255)
            outline_color = (0, 0, 0)
        else:
            fill_color = (40, 40, 40)
            outline_color = (220, 220, 220)

        # Draw different shapes for each piece type
        if piece.piece_type == PieceType.PAWN:
            self._draw_pawn(center_x, center_y, size, fill_color, outline_color)
        elif piece.piece_type == PieceType.ROOK:
            self._draw_rook(center_x, center_y, size, fill_color, outline_color)
        elif piece.piece_type == PieceType.KNIGHT:
            self._draw_knight(center_x, center_y, size, fill_color, outline_color)
        elif piece.piece_type == PieceType.BISHOP:
            self._draw_bishop(center_x, center_y, size, fill_color, outline_color)
        elif piece.piece_type == PieceType.QUEEN:
            self._draw_queen(center_x, center_y, size, fill_color, outline_color)
        elif piece.piece_type == PieceType.KING:
            self._draw_king(center_x, center_y, size, fill_color, outline_color)

    def _draw_pawn(self, cx: int, cy: int, size: int, fill: tuple, outline: tuple):
        """Draw a pawn (small circle with a top)."""
        r = size // 3
        # Base
        pygame.draw.circle(self._screen, fill, (cx, cy + r//2), r)
        pygame.draw.circle(self._screen, outline, (cx, cy + r//2), r, 3)
        # Top ball
        pygame.draw.circle(self._screen, fill, (cx, cy - r//2), r//2)
        pygame.draw.circle(self._screen, outline, (cx, cy - r//2), r//2, 2)

    def _draw_rook(self, cx: int, cy: int, size: int, fill: tuple, outline: tuple):
        """Draw a rook (castle tower)."""
        w = size // 2
        h = size // 2
        # Main body
        rect = pygame.Rect(cx - w//2, cy - h//2, w, h)
        pygame.draw.rect(self._screen, fill, rect)
        pygame.draw.rect(self._screen, outline, rect, 3)
        # Battlements (3 squares on top)
        bw = w // 4
        for i in range(3):
            if i % 2 == 0:
                br = pygame.Rect(cx - w//2 + i*bw, cy - h//2 - bw, bw, bw)
                pygame.draw.rect(self._screen, fill, br)
                pygame.draw.rect(self._screen, outline, br, 2)

    def _draw_knight(self, cx: int, cy: int, size: int, fill: tuple, outline: tuple):
        """Draw a knight (horse head profile - L shape)."""
        s = size // 3
        # L-shaped polygon (simplified horse head)
        points = [
            (cx - s, cy + s),      # bottom left
            (cx - s, cy),          # middle left
            (cx, cy - s),          # top middle
            (cx + s//2, cy - s//2), # ear
            (cx + s, cy),          # nose
            (cx + s//2, cy + s)    # bottom right
        ]
        pygame.draw.polygon(self._screen, fill, points)
        pygame.draw.polygon(self._screen, outline, points, 3)

    def _draw_bishop(self, cx: int, cy: int, size: int, fill: tuple, outline: tuple):
        """Draw a bishop (pointed hat)."""
        w = size // 3
        h = size // 2
        # Triangle (bishop's hat)
        points = [
            (cx, cy - h//2),           # top point
            (cx - w, cy + h//2),        # bottom left
            (cx + w, cy + h//2)         # bottom right
        ]
        pygame.draw.polygon(self._screen, fill, points)
        pygame.draw.polygon(self._screen, outline, points, 3)
        # Top cross
        pygame.draw.circle(self._screen, fill, (cx, cy - h//2), w//4)
        pygame.draw.circle(self._screen, outline, (cx, cy - h//2), w//4, 2)

    def _draw_queen(self, cx: int, cy: int, size: int, fill: tuple, outline: tuple):
        """Draw a queen (crown with 3 points)."""
        w = size // 2
        h = size // 3
        # Base
        base_rect = pygame.Rect(cx - w//2, cy, w, h//2)
        pygame.draw.rect(self._screen, fill, base_rect)
        pygame.draw.rect(self._screen, outline, base_rect, 2)
        # Crown points
        for i in [-1, 0, 1]:
            pygame.draw.circle(self._screen, fill, (cx + i*w//3, cy - h//3), w//6)
            pygame.draw.circle(self._screen, outline, (cx + i*w//3, cy - h//3), w//6, 2)

    def _draw_king(self, cx: int, cy: int, size: int, fill: tuple, outline: tuple):
        """Draw a king (cross/large crown)."""
        w = size // 2
        # Base
        base_rect = pygame.Rect(cx - w//2, cy, w, w//3)
        pygame.draw.rect(self._screen, fill, base_rect)
        pygame.draw.rect(self._screen, outline, base_rect, 2)
        # Cross on top
        cross_w = w // 4
        # Vertical bar
        pygame.draw.rect(self._screen, fill, (cx - cross_w//2, cy - w//2, cross_w, w//2))
        pygame.draw.rect(self._screen, outline, (cx - cross_w//2, cy - w//2, cross_w, w//2), 2)
        # Horizontal bar
        pygame.draw.rect(self._screen, fill, (cx - cross_w, cy - w//3, cross_w*2, cross_w))
        pygame.draw.rect(self._screen, outline, (cx - cross_w, cy - w//3, cross_w*2, cross_w), 2)

    def _draw_captured_pieces(self, game: Game):
        """Draw captured pieces on the right side panel."""
        panel_x = BOARD_SIZE * SQUARE_SIZE
        panel_width = CAPTURED_PANEL_WIDTH

        # Draw panel background
        panel_rect = pygame.Rect(panel_x, 0, panel_width, BOARD_SIZE * SQUARE_SIZE)
        self._draw_gradient_rect(self._screen, panel_x, 0, panel_width, BOARD_SIZE * SQUARE_SIZE,
                                self.COLORS['bg_secondary'], self.COLORS['bg_primary'])

        # Title
        title = self._font_small.render("Captured", True, self.COLORS['text_primary'])
        self._screen.blit(title, (panel_x + 10, 10))

        # Separate captured pieces by color
        white_captured = []
        black_captured = []

        for piece in game.board._captured_pieces:
            if piece.color == PieceColor.WHITE:
                white_captured.append(piece)
            else:
                black_captured.append(piece)

        # Draw white's captured pieces (pieces white lost)
        y_offset = 45
        self._draw_text("White lost:", (panel_x + 10, y_offset), self._font_small, (200, 200, 200))
        y_offset += 25
        for i, piece in enumerate(white_captured):
            x = panel_x + 15 + (i % 4) * 45
            y = y_offset + (i // 4) * 45
            self._draw_piece_small(piece, x, y, 35)

        # Draw black's captured pieces (pieces black lost)
        y_offset = 250
        self._draw_text("Black lost:", (panel_x + 10, y_offset), self._font_small, (200, 200, 200))
        y_offset += 25
        for i, piece in enumerate(black_captured):
            x = panel_x + 15 + (i % 4) * 45
            y = y_offset + (i // 4) * 45
            self._draw_piece_small(piece, x, y, 35)

    def _draw_piece_small(self, piece: Piece, x: int, y: int, size: int):
        """Draw a small version of a piece for captured pieces panel."""
        # Use the same drawing logic but smaller
        self._draw_piece_modern_fallback(piece, x, y, size)

    def _draw_modern_ui(self, game: Game):
        """Draw modern UI with gradients and effects."""
        ui_y = BOARD_SIZE * SQUARE_SIZE

        # Draw status bar with gradient
        self._draw_gradient_rect(self._screen, 0, ui_y, WINDOW_WIDTH, 100,
                                self.COLORS['bg_secondary'], self.COLORS['bg_primary'])

        # Draw status message with glow
        status_msg = game.get_status_message()
        self._draw_text_with_glow(status_msg, (20, ui_y + 15),
                                 self._font_medium, self.COLORS['text_primary'])

        # Draw game info
        info_y = ui_y + 55

        # Move count
        move_text = f"Move: {game.move_count}"
        self._draw_text(move_text, (20, info_y), self._font_small, self.COLORS['text_secondary'])

        # AI Difficulty
        difficulty_text = f"AI: {game.ai.difficulty.name}"
        self._draw_text(difficulty_text, (150, info_y), self._font_small, self.COLORS['text_secondary'])

        # Player color
        player_str = "White" if game.player_color == PieceColor.WHITE else "Black"
        player_text = f"You: {player_str}"
        self._draw_text(player_text, (280, info_y), self._font_small, self.COLORS['text_secondary'])

        # Draw turn indicator
        turn_color = (255, 255, 255) if game.current_turn == PieceColor.WHITE else (0, 0, 0)
        pygame.draw.circle(self._screen, turn_color, (WINDOW_WIDTH - 30, ui_y + 30), 12)
        pygame.draw.circle(self._screen, self.COLORS['accent'], (WINDOW_WIDTH - 30, ui_y + 30), 12, 2)

        # Draw control buttons
        self._draw_buttons(game)

    def _draw_buttons(self, game: Game):
        """Draw interactive buttons."""
        current_difficulty = game.ai.difficulty.name.lower()

        for button_id, button in self._buttons.items():
            rect = button['rect']
            text = button['text']

            # Determine button state
            is_hovered = self._hovered_button == button_id
            is_active = (button_id == current_difficulty)

            # Button color based on state
            if is_active:
                bg_color = self.COLORS['accent']
                text_color = self.COLORS['text_primary']
            elif is_hovered:
                bg_color = self.COLORS['button_hover']
                text_color = self.COLORS['text_primary']
            else:
                bg_color = self.COLORS['bg_secondary']
                text_color = self.COLORS['text_secondary']

            # Draw button background with gradient
            self._draw_gradient_rect(self._screen, rect.x, rect.y, rect.width, rect.height,
                                    bg_color, tuple(max(0, c - 20) for c in bg_color))

            # Draw button border
            border_color = self.COLORS['accent'] if is_hovered or is_active else self.COLORS['text_secondary']
            pygame.draw.rect(self._screen, border_color, rect, 2, border_radius=5)

            # Draw button text centered
            text_surface = self._font_small.render(text, True, text_color)
            text_rect = text_surface.get_rect(center=rect.center)
            self._screen.blit(text_surface, text_rect)

    def _draw_text(self, text: str, pos: Tuple[int, int], font: pygame.font.Font,
                  color: Tuple[int, int, int]):
        """Draw text at position."""
        text_surface = font.render(text, True, color)
        self._screen.blit(text_surface, pos)

    def _draw_text_with_glow(self, text: str, pos: Tuple[int, int], font: pygame.font.Font,
                            color: Tuple[int, int, int]):
        """Draw text with glow effect."""
        # Draw glow
        glow_surface = font.render(text, True, (*color, 100))
        for dx, dy in [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, -1), (0, 1), (-1, 0), (1, 0)]:
            self._screen.blit(glow_surface, (pos[0] + dx, pos[1] + dy))

        # Draw text
        text_surface = font.render(text, True, color)
        self._screen.blit(text_surface, pos)

    def get_square_from_mouse(self, pos: Tuple[int, int]) -> Optional[Tuple[int, int]]:
        """Convert mouse position to board coordinates."""
        x, y = pos

        if x < 0 or x >= BOARD_SIZE * SQUARE_SIZE or y < 0 or y >= BOARD_SIZE * SQUARE_SIZE:
            return None

        col = x // SQUARE_SIZE
        row = y // SQUARE_SIZE

        return (row, col)

    def handle_button_click(self, pos: Tuple[int, int]) -> Optional[str]:
        """
        Handle button click.

        Args:
            pos: Mouse click position

        Returns:
            Action string if a button was clicked, None otherwise
        """
        for button_id, button in self._buttons.items():
            if button['rect'].collidepoint(pos):
                return button['action']
        return None

    def animate_move(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int], is_capture: bool = False):
        """
        Animate a piece move.

        Args:
            from_pos: Starting board position (row, col)
            to_pos: Ending board position (row, col)
            is_capture: Whether this move captures a piece
        """
        # Store last move for highlighting
        self._last_move = (from_pos, to_pos)

        # Calculate pixel positions
        from_pixel = (from_pos[1] * SQUARE_SIZE + 5, from_pos[0] * SQUARE_SIZE + 5)
        to_pixel = (to_pos[1] * SQUARE_SIZE + 5, to_pos[0] * SQUARE_SIZE + 5)

        # Animate piece movement - SLOWER for better visibility
        self._anim_manager.animate_piece_move(to_pos, from_pixel, to_pixel, duration=0.6)

        # Emit effects
        if is_capture:
            center_x = to_pos[1] * SQUARE_SIZE + SQUARE_SIZE // 2
            center_y = to_pos[0] * SQUARE_SIZE + SQUARE_SIZE // 2
            self._anim_manager.emit_capture_effect(center_x, center_y)
        else:
            center_x = to_pos[1] * SQUARE_SIZE + SQUARE_SIZE // 2
            center_y = to_pos[0] * SQUARE_SIZE + SQUARE_SIZE // 2
            self._anim_manager.emit_move_effect(center_x, center_y)

    def animate_piece_selection(self, pos: Tuple[int, int]):
        """Animate piece selection with scale effect - SMOOTHER."""
        self._anim_manager.animate_piece_scale(pos, 1.0, 1.15, duration=0.3)

    def draw_game_over_overlay(self, game: Game):
        """Draw modern game over overlay."""
        if not game.is_game_over():
            return

        # Create semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self._screen.blit(overlay, (0, 0))

        # Draw game over panel
        panel_width = 400
        panel_height = 200
        panel_x = (WINDOW_WIDTH - panel_width) // 2
        panel_y = (WINDOW_HEIGHT - panel_height) // 2

        # Panel background with gradient
        panel_surface = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        self._draw_gradient_rect(panel_surface, 0, 0, panel_width, panel_height,
                                (60, 60, 60), (40, 40, 40))

        # Panel border
        pygame.draw.rect(panel_surface, self.COLORS['accent'], (0, 0, panel_width, panel_height), 3)

        self._screen.blit(panel_surface, (panel_x, panel_y))

        # Draw message
        message = game.get_status_message()
        text = self._font_large.render(message, True, self.COLORS['text_primary'])
        text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 60))
        self._screen.blit(text, text_rect)

        # Draw instructions
        instruction = "Press R to restart • Q to quit"
        inst_text = self._font_small.render(instruction, True, self.COLORS['text_secondary'])
        inst_rect = inst_text.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 140))
        self._screen.blit(inst_text, inst_rect)

    def is_animating(self) -> bool:
        """Check if any animations are currently running."""
        return self._anim_manager.is_animating()

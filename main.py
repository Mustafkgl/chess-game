#!/usr/bin/env python3
"""
Chess Game - Main Entry Point

A fully functional single-player chess game with AI opponent.
Built with Python and Pygame using strict OOP principles.
"""
import pygame
import sys

from models import Game, GameState
from ui import ModernChessRenderer
from utils.constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    PieceColor, PieceType, Difficulty
)


class ChessGame:
    """
    Main application class for the Chess game.

    Handles the Pygame event loop, user input, and game flow.
    """

    def __init__(self):
        """Initialize the chess application."""
        # Initialize Pygame
        pygame.init()
        pygame.display.set_caption("Chess - AI Opponent")

        # Create window
        self._screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self._clock = pygame.time.Clock()
        self._running = True

        # Initialize game components
        self._game = Game(player_color=PieceColor.WHITE, ai_difficulty=Difficulty.MEDIUM)
        self._renderer = ModernChessRenderer(self._screen)

        # State for pawn promotion
        self._promotion_pending = False
        self._promotion_move = None

        # Track delta time for animations
        self._dt = 0.0
        self._last_move = None  # Track last move for animation
        self._mouse_pos = None  # Track mouse position for hover effects

    def run(self):
        """Main game loop."""
        # If player is playing as Black, let AI make the first move
        if self._game.player_color == PieceColor.BLACK and not self._game.is_game_over():
            pygame.time.wait(500)  # Small delay
            self._game.make_ai_move()

        while self._running:
            # Calculate delta time in seconds
            self._dt = self._clock.tick(FPS) / 1000.0

            self._handle_events()
            self._update()
            self._render()

        self._quit()

    def _handle_events(self):
        """Handle Pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._running = False

            elif event.type == pygame.KEYDOWN:
                self._handle_keyboard(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    # Check if button was clicked first
                    button_action = self._renderer.handle_button_click(event.pos)
                    if button_action:
                        self._handle_button_action(button_action)
                    else:
                        self._handle_mouse_click(event.pos)

            elif event.type == pygame.MOUSEMOTION:
                # Track mouse position for hover effects
                self._mouse_pos = event.pos

    def _handle_button_action(self, action: str):
        """
        Handle button actions from UI.

        Args:
            action: Action string from button click
        """
        if action == 'difficulty_easy':
            self._game.ai.difficulty = Difficulty.EASY
            print("AI Difficulty set to EASY")
        elif action == 'difficulty_medium':
            self._game.ai.difficulty = Difficulty.MEDIUM
            print("AI Difficulty set to MEDIUM")
        elif action == 'difficulty_hard':
            self._game.ai.difficulty = Difficulty.HARD
            print("AI Difficulty set to HARD")
        elif action == 'reset':
            self._game.reset()
            print("Game reset")
            # If player is Black, AI should make first move
            if self._game.player_color == PieceColor.BLACK:
                pygame.time.wait(500)
                self._game.make_ai_move()
        elif action == 'flip':
            new_color = self._game.player_color.opposite()
            self._game.reset(player_color=new_color)
            print(f"Playing as {'White' if new_color == PieceColor.WHITE else 'Black'}")
            # If player is now Black, AI (White) should make first move
            if new_color == PieceColor.BLACK:
                pygame.time.wait(500)
                self._game.make_ai_move()

    def _handle_keyboard(self, event):
        """
        Handle keyboard input.

        Args:
            event: The keyboard event
        """
        # Restart game
        if event.key == pygame.K_r:
            self._game.reset()

        # Quit game
        elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            self._running = False

        # Change difficulty
        elif event.key == pygame.K_1:
            self._game.ai.difficulty = Difficulty.EASY
            print("AI Difficulty set to EASY")

        elif event.key == pygame.K_2:
            self._game.ai.difficulty = Difficulty.MEDIUM
            print("AI Difficulty set to MEDIUM")

        elif event.key == pygame.K_3:
            self._game.ai.difficulty = Difficulty.HARD
            print("AI Difficulty set to HARD")

        # Flip board (change player color)
        elif event.key == pygame.K_f:
            new_color = self._game.player_color.opposite()
            self._game.reset(player_color=new_color)
            print(f"Playing as {'White' if new_color == PieceColor.WHITE else 'Black'}")

        # Handle pawn promotion selection
        elif self._promotion_pending:
            promotion_type = None
            if event.key == pygame.K_q:
                promotion_type = PieceType.QUEEN
            elif event.key == pygame.K_r:
                promotion_type = PieceType.ROOK
            elif event.key == pygame.K_b:
                promotion_type = PieceType.BISHOP
            elif event.key == pygame.K_n or event.key == pygame.K_k:
                promotion_type = PieceType.KNIGHT

            if promotion_type and self._promotion_move:
                row, col = self._promotion_move
                self._game.make_move(row, col, promotion_type)
                self._promotion_pending = False
                self._promotion_move = None

    def _handle_mouse_click(self, pos):
        """
        Handle mouse click events.

        Args:
            pos: Mouse position (x, y)
        """
        if self._promotion_pending:
            return  # Wait for promotion selection

        # Get square coordinates
        square = self._renderer.get_square_from_mouse(pos)
        if not square:
            return

        row, col = square

        # Only allow player interaction on their turn and if game is not over
        if not self._game.is_player_turn() or self._game.is_game_over():
            return

        # If a piece is already selected, try to move it
        if self._game.selected_piece:
            # Check if this is a pawn promotion move
            piece = self._game.selected_piece
            if piece.piece_type == PieceType.PAWN and (row, col) in self._game.valid_moves:
                if (piece.color == PieceColor.WHITE and row == 0) or \
                   (piece.color == PieceColor.BLACK and row == 7):
                    # Pawn promotion - show selection prompt
                    self._promotion_pending = True
                    self._promotion_move = (row, col)
                    print("Pawn promotion! Press Q (Queen), R (Rook), B (Bishop), or N (Knight)")
                    return

            # Check if this will be a capture BEFORE making the move
            target_piece = self._game.board.get_piece(row, col)
            is_capture = target_piece is not None and target_piece.color != piece.color

            # Store original position before move
            from_pos = piece.position

            # Try to make the move
            if self._game.make_move(row, col):
                # Move successful - trigger animation
                to_pos = (row, col)

                # Trigger move animation
                self._renderer.animate_move(from_pos, to_pos, is_capture)
                self._last_move = (from_pos, to_pos)
            else:
                # Move failed, try to select a different piece
                self._game.deselect_piece()
                self._game.select_piece(row, col)
        else:
            # No piece selected, try to select one
            if self._game.select_piece(row, col):
                # Piece selected - trigger selection animation
                self._renderer.animate_piece_selection((row, col))

    def _update(self):
        """Update game state."""
        # Update animations
        self._renderer.update(self._dt)

        # Let AI make a move if it's their turn
        if self._game.is_ai_turn() and not self._game.is_game_over():
            # Wait for any ongoing animations to complete
            if self._renderer.is_animating():
                return

            # Add delay so player can see AI thinking - LONGER for better UX
            pygame.time.wait(500)

            move_result = self._game.make_ai_move()
            if move_result:
                from_pos, to_pos = move_result
                print(f"AI moved from {from_pos} to {to_pos}")

                # Note: Could enhance Game class to return capture info
                # For now, default to no capture for AI animations
                is_capture = False

                # Trigger move animation for AI
                self._renderer.animate_move(from_pos, to_pos, is_capture)
                self._last_move = (from_pos, to_pos)

    def _render(self):
        """Render the game."""
        # Pass mouse position for hover effects
        self._renderer.render(self._game, mouse_pos=self._mouse_pos)

        # Draw game over overlay if needed
        if self._game.is_game_over():
            self._renderer.draw_game_over_overlay(self._game)

        # Update display
        pygame.display.flip()

    def _quit(self):
        """Clean up and quit the application."""
        pygame.quit()
        sys.exit()


def main():
    """Entry point for the application."""
    print("=" * 50)
    print("Chess Game with AI Opponent")
    print("=" * 50)
    print("\nControls:")
    print("  - Click to select and move pieces")
    print("  - R: Restart game")
    print("  - F: Flip board (change color)")
    print("  - 1/2/3: Change AI difficulty (Easy/Medium/Hard)")
    print("  - Q or ESC: Quit game")
    print("\nStarting game...")
    print("=" * 50)

    app = ChessGame()
    app.run()


if __name__ == "__main__":
    main()

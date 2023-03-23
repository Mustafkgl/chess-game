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

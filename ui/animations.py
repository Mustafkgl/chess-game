"""
Advanced animation system for smooth transitions and effects.
"""
import pygame
import math
import random
from typing import Callable, List, Tuple, Optional
from dataclasses import dataclass


class EasingFunctions:
    """Collection of easing functions for smooth animations."""

    @staticmethod
    def linear(t: float) -> float:
        """Linear easing (no acceleration)."""
        return t

    @staticmethod
    def ease_in_quad(t: float) -> float:
        """Quadratic ease-in."""
        return t * t

    @staticmethod
    def ease_out_quad(t: float) -> float:
        """Quadratic ease-out."""
        return t * (2 - t)

    @staticmethod
    def ease_in_out_quad(t: float) -> float:
        """Quadratic ease-in-out."""
        return 2 * t * t if t < 0.5 else -1 + (4 - 2 * t) * t

    @staticmethod
    def ease_in_cubic(t: float) -> float:
        """Cubic ease-in."""
        return t * t * t

    @staticmethod
    def ease_out_cubic(t: float) -> float:
        """Cubic ease-out."""
        return 1 + (t - 1) ** 3

    @staticmethod
    def ease_in_out_cubic(t: float) -> float:
        """Cubic ease-in-out."""
        return 4 * t * t * t if t < 0.5 else 1 + (t - 1) * (2 * (t - 2)) ** 2

    @staticmethod
    def ease_out_elastic(t: float) -> float:
        """Elastic ease-out (bouncy effect)."""
        if t == 0 or t == 1:
            return t
        return math.pow(2, -10 * t) * math.sin((t - 0.075) * (2 * math.pi) / 0.3) + 1

    @staticmethod
    def ease_out_bounce(t: float) -> float:
        """Bounce ease-out."""
        if t < 1 / 2.75:
            return 7.5625 * t * t
        elif t < 2 / 2.75:
            t -= 1.5 / 2.75
            return 7.5625 * t * t + 0.75
        elif t < 2.5 / 2.75:
            t -= 2.25 / 2.75
            return 7.5625 * t * t + 0.9375
        else:
            t -= 2.625 / 2.75
            return 7.5625 * t * t + 0.984375

    @staticmethod
    def ease_in_out_back(t: float) -> float:
        """Back ease-in-out (overshooting effect)."""
        c1 = 1.70158
        c2 = c1 * 1.525

        if t < 0.5:
            return (math.pow(2 * t, 2) * ((c2 + 1) * 2 * t - c2)) / 2
        else:
            return (math.pow(2 * t - 2, 2) * ((c2 + 1) * (t * 2 - 2) + c2) + 2) / 2


@dataclass
class Animation:
    """Represents a single animation."""
    duration: float  # in seconds
    elapsed: float = 0.0
    easing: Callable[[float], float] = EasingFunctions.ease_out_cubic
    on_complete: Optional[Callable] = None

    def update(self, dt: float) -> float:
        """
        Update animation and return progress (0.0 to 1.0).

        Args:
            dt: Delta time in seconds

        Returns:
            Animation progress with easing applied
        """
        self.elapsed += dt
        if self.elapsed >= self.duration:
            self.elapsed = self.duration
            if self.on_complete:
                self.on_complete()
            return 1.0

        progress = self.elapsed / self.duration
        return self.easing(progress)

    def is_complete(self) -> bool:
        """Check if animation is complete."""
        return self.elapsed >= self.duration


class PieceAnimation:
    """Animation for piece movement."""

    def __init__(self, start_pos: Tuple[int, int], end_pos: Tuple[int, int],
                 duration: float = 0.3, easing: Callable = EasingFunctions.ease_out_cubic):
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.animation = Animation(duration, easing=easing)
        self.current_pos = start_pos  # Cache current position

    def update(self, dt: float) -> Tuple[float, float]:
        """
        Update and get current position.

        Args:
            dt: Delta time in seconds

        Returns:
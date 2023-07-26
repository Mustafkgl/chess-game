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
            Current (x, y) position
        """
        progress = self.animation.update(dt)

        x = self.start_pos[0] + (self.end_pos[0] - self.start_pos[0]) * progress
        y = self.start_pos[1] + (self.end_pos[1] - self.start_pos[1]) * progress

        self.current_pos = (x, y)
        return self.current_pos

    def get_current_position(self) -> Tuple[float, float]:
        """Get the last computed position without updating."""
        return self.current_pos

    def is_complete(self) -> bool:
        """Check if animation is complete."""
        return self.animation.is_complete()


class ScaleAnimation:
    """Animation for scaling effects."""

    def __init__(self, start_scale: float, end_scale: float,
                 duration: float = 0.2, easing: Callable = EasingFunctions.ease_in_out_back):
        self.start_scale = start_scale
        self.end_scale = end_scale
        self.animation = Animation(duration, easing=easing)
        self.current_scale = start_scale  # Cache current scale

    def update(self, dt: float) -> float:
        """Update and get current scale."""
        progress = self.animation.update(dt)
        self.current_scale = self.start_scale + (self.end_scale - self.start_scale) * progress
        return self.current_scale

    def get_current_scale(self) -> float:
        """Get the last computed scale without updating."""
        return self.current_scale

    def is_complete(self) -> bool:
        """Check if animation is complete."""
        return self.animation.is_complete()


class FadeAnimation:
    """Animation for fade in/out effects."""

    def __init__(self, start_alpha: int, end_alpha: int,
                 duration: float = 0.3, easing: Callable = EasingFunctions.ease_in_out_quad):
        self.start_alpha = start_alpha
        self.end_alpha = end_alpha
        self.animation = Animation(duration, easing=easing)

    def update(self, dt: float) -> int:
        """Update and get current alpha value."""
        progress = self.animation.update(dt)
        return int(self.start_alpha + (self.end_alpha - self.start_alpha) * progress)

    def is_complete(self) -> bool:
        """Check if animation is complete."""
        return self.animation.is_complete()


@dataclass
class Particle:
    """Single particle for particle effects."""
    x: float
    y: float
    vx: float
    vy: float
    lifetime: float
    max_lifetime: float
    color: Tuple[int, int, int]
    size: float
    gravity: float = 200.0

    def update(self, dt: float):
        """Update particle physics."""
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt
        self.lifetime -= dt

    def is_alive(self) -> bool:
        """Check if particle is still alive."""
        return self.lifetime > 0

    def get_alpha(self) -> int:
        """Get alpha based on remaining lifetime."""
        return int(255 * (self.lifetime / self.max_lifetime))


class ParticleSystem:
    """System for managing particle effects."""

    def __init__(self):
        self.particles: List[Particle] = []

    def emit_burst(self, x: float, y: float, count: int = 20,
                   color: Tuple[int, int, int] = (255, 215, 0)):
        """
        Emit a burst of particles (for captures, special moves).

        Args:
            x: X position
            y: Y position
            count: Number of particles
            color: Particle color
        """
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 200)

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed - 100  # Upward bias

            lifetime = random.uniform(1.0, 2.5)  # LONGER lifetime for slower animation
            size = random.uniform(3, 8)  # Bigger particles

            particle = Particle(
                x=x, y=y, vx=vx, vy=vy,
                lifetime=lifetime, max_lifetime=lifetime,
                color=color, size=size
            )
            self.particles.append(particle)

    def emit_trail(self, x: float, y: float, count: int = 5,
                   color: Tuple[int, int, int] = (255, 255, 255)):
        """
        Emit a trail of particles (for piece movement).

        Args:
            x: X position
            y: Y position
            count: Number of particles
            color: Particle color
        """
        for _ in range(count):
            vx = random.uniform(-20, 20)
            vy = random.uniform(-20, 20)

            lifetime = random.uniform(0.5, 1.0)  # LONGER for smoother trail
            size = random.uniform(2, 4)  # Slightly bigger

            particle = Particle(
                x=x, y=y, vx=vx, vy=vy,
                lifetime=lifetime, max_lifetime=lifetime,
                color=color, size=size, gravity=0
            )
            self.particles.append(particle)

    def update(self, dt: float):
        """Update all particles."""
        for particle in self.particles[:]:
            particle.update(dt)
            if not particle.is_alive():
                self.particles.remove(particle)

    def render(self, surface: pygame.Surface):
        """Render all particles."""
        for particle in self.particles:
            alpha = particle.get_alpha()
            if alpha > 0:
                color = (*particle.color, alpha)

                # Create temporary surface for alpha blending
                temp_surface = pygame.Surface((int(particle.size * 2), int(particle.size * 2)), pygame.SRCALPHA)
                pygame.draw.circle(temp_surface, color,
                                 (int(particle.size), int(particle.size)),
                                 int(particle.size))

                surface.blit(temp_surface, (int(particle.x - particle.size),
                                           int(particle.y - particle.size)))

    def clear(self):
        """Clear all particles."""
        self.particles.clear()


class AnimationManager:
    """Manages all animations in the game."""

    def __init__(self):
        self.piece_animations: dict = {}  # (row, col) -> PieceAnimation
        self.scale_animations: dict = {}  # (row, col) -> ScaleAnimation
        self.fade_animations: list = []
        self.particle_system = ParticleSystem()

    def animate_piece_move(self, piece_key: Tuple[int, int],
                          start_pos: Tuple[int, int], end_pos: Tuple[int, int],
                          duration: float = 0.3):
        """
        Animate a piece moving from start to end position.

        Args:
            piece_key: (row, col) of the piece
            start_pos: Starting pixel position (x, y)
            end_pos: Ending pixel position (x, y)
            duration: Animation duration in seconds
        """
        self.piece_animations[piece_key] = PieceAnimation(start_pos, end_pos, duration)

    def animate_piece_scale(self, piece_key: Tuple[int, int],
                           start_scale: float, end_scale: float,
                           duration: float = 0.2):
        """
        Animate a piece scaling up/down.

        Args:
            piece_key: (row, col) of the piece
            start_scale: Starting scale (1.0 = normal)
            end_scale: Ending scale
            duration: Animation duration in seconds
        """
        self.scale_animations[piece_key] = ScaleAnimation(start_scale, end_scale, duration)

    def emit_capture_effect(self, x: float, y: float):
        """Emit particles for capture effect."""
        self.particle_system.emit_burst(x, y, count=30, color=(255, 100, 100))

    def emit_move_effect(self, x: float, y: float):
        """Emit particles for move effect."""
        self.particle_system.emit_burst(x, y, count=15, color=(150, 200, 255))

    def update(self, dt: float):
        """Update all animations."""
        # Update piece animations
        for key in list(self.piece_animations.keys()):
            anim = self.piece_animations[key]
            anim.update(dt)
            if anim.is_complete():
                del self.piece_animations[key]

        # Update scale animations
        for key in list(self.scale_animations.keys()):
            anim = self.scale_animations[key]
            anim.update(dt)
            if anim.is_complete():
                del self.scale_animations[key]

        # Update particles
        self.particle_system.update(dt)

    def get_piece_position(self, piece_key: Tuple[int, int]) -> Optional[Tuple[float, float]]:
        """Get animated position of a piece, or None if not animating."""
        if piece_key in self.piece_animations:
            return self.piece_animations[piece_key].get_current_position()
        return None

    def get_piece_scale(self, piece_key: Tuple[int, int]) -> float:
        """Get animated scale of a piece, or 1.0 if not animating."""
        if piece_key in self.scale_animations:
            return self.scale_animations[piece_key].get_current_scale()
        return 1.0

    def is_animating(self) -> bool:
        """Check if any animations are running."""
        return bool(self.piece_animations or self.scale_animations or self.particle_system.particles)

    def clear(self):
        """Clear all animations."""
        self.piece_animations.clear()
        self.scale_animations.clear()
        self.fade_animations.clear()
        self.particle_system.clear()

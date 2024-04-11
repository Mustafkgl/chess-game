# Chess Game with AI Opponent

> 📖 **[English Documentation](README_EN.md)** ✓ | **[Türkçe Dokümantasyon](README.md)**

A fully functional single-player Chess application built with **Python** and **Pygame**, featuring an AI opponent powered by the Minimax algorithm with Alpha-Beta pruning.

## Features

- **Complete Chess Implementation**: All standard chess rules including castling, en passant, and pawn promotion
- **AI Opponent**: Minimax algorithm with Alpha-Beta pruning for intelligent gameplay
- **Three Difficulty Levels**: Easy, Medium, and Hard
- **Professional Visualization**: Custom-drawn piece shapes, cinematic animations, and particle effects
- **Captured Pieces Panel**: Display all captured pieces in a side panel
- **Smooth Animations**: Easing functions for fluid move animations and visual effects
- **Cross-Platform**: Runs on Linux (Fedora), Windows, and macOS
- **Object-Oriented Design**: Strict OOP principles with abstract base classes
- **Interactive UI Controls**: Clickable buttons for difficulty settings and game controls

## Project Structure

```
satranc_proje/
│
├── main.py                 # Entry point and main game loop
├── requirements.txt        # Python dependencies
├── README.md              # Turkish documentation
├── README_EN.md           # English documentation (this file)
│
├── models/                # Game logic models
│   ├── __init__.py
│   ├── piece.py          # Abstract Piece base class
│   ├── pieces.py         # Concrete piece implementations (Pawn, Rook, etc.)
│   ├── board.py          # Board state and move validation
│   └── game.py           # Game flow management
│
├── ai/                    # AI engine
│   ├── __init__.py
│   └── engine.py         # Minimax with Alpha-Beta pruning
│
├── ui/                    # Rendering
│   ├── __init__.py
│   ├── renderer.py        # Base renderer
│   ├── advanced_renderer.py  # Modern renderer (custom piece shapes)
│   └── animations.py      # Animation system
│
├── utils/                 # Utilities and constants
│   ├── __init__.py
│   └── constants.py      # Game constants, enums, and configuration
│
└── assets/               # Optional: piece images (PNG files)
    ├── white_pawn.png
    ├── white_rook.png
    ├── white_knight.png
    ├── white_bishop.png
    ├── white_queen.png
    ├── white_king.png
    ├── black_pawn.png
    ├── black_rook.png
    ├── black_knight.png
    ├── black_bishop.png
    ├── black_queen.png
    └── black_king.png
```

## Setup Instructions (Fedora Linux)

### 1. Prerequisites

Ensure you have Python 3.8+ installed:

```bash
python3 --version
```

### 2. Create Virtual Environment

```bash
# Navigate to the project directory
cd /home/fedora/satranc_proje

# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the Game

```bash
python3 main.py
```

## Setup Instructions (Windows)

```cmd
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## Setup Instructions (macOS)

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip3 install -r requirements.txt

# Run the game
python3 main.py
```

## How to Play

### Controls

- **Left Click**: Select and move pieces
- **R**: Restart the game
- **F**: Flip board (switch player color)
- **1**: Set AI difficulty to Easy
- **2**: Set AI difficulty to Medium
- **3**: Set AI difficulty to Hard
- **Q or ESC**: Quit the game

### Game Rules

- **Standard Chess Rules**: The game follows all official chess rules
- **Castling**: Move the king two squares toward a rook to castle (if conditions are met)
- **En Passant**: Capture an opponent's pawn that has just moved two squares
- **Pawn Promotion**: When a pawn reaches the opposite end, press Q/R/B/N to promote to Queen/Rook/Bishop/Knight

### AI Difficulty Levels

- **Easy (Depth 1)**: Makes simple moves, sometimes random - good for beginners
- **Medium (Depth 2)**: Looks ahead 2 moves - moderate challenge
- **Hard (Depth 3)**: Looks ahead 3 moves - challenging opponent

## Architecture

### Object-Oriented Design Principles

This project is built with industry-standard **strict OOP principles** and **SOLID principles**:

#### SOLID Principles

1. **Single Responsibility Principle**:
   - Each class has a single responsibility
   - `Board`: Only manages board state
   - `ChessAI`: Only makes AI decisions
   - `ModernChessRenderer`: Only handles visualization
   - `AnimationManager`: Only manages animations

2. **Open/Closed Principle**:
   - Classes are open for extension, closed for modification
   - New piece types can be added by inheriting from `Piece` abstract base class
   - No need to modify existing code

3. **Liskov Substitution Principle**:
   - All `Piece` subclasses can substitute each other
   - `Board.get_piece()` can return any `Piece` derivative
   - Polymorphism ensures each piece type uses the same interface

4. **Interface Segregation Principle**:
   - Abstract base classes only enforce necessary methods
   - `Piece` only requires `get_valid_moves()` and `get_legal_moves()` methods
   - No unnecessary method enforcement

5. **Dependency Inversion Principle**:
   - High-level modules don't depend on low-level modules
   - `Game` class depends on `Piece` abstraction, not concrete `Pawn`, `Rook` classes
   - Loose coupling achieved through dependency injection

#### OOP Principles Implementation

**1. Encapsulation**:
```python
class Piece:
    def __init__(self, color, position, piece_type):
        self._color = color          # Private attribute
        self._position = position    # Private attribute
        self._has_moved = False      # Private state
        self._piece_type = piece_type

    @property
    def color(self):
        """Controlled read access"""
        return self._color

    @property
    def position(self):
        """Position getter"""
        return self._position

    @position.setter
    def position(self, value):
        """Position setter - with has_moved tracking"""
        if value != self._position and not self._has_moved:
            self._has_moved = True
        self._position = value
```

**2. Abstraction**:
```python
from abc import ABC, abstractmethod

class Piece(ABC):
    """Abstract base class - cannot be instantiated directly"""

    @abstractmethod
    def get_valid_moves(self, board) -> List[Tuple[int, int]]:
        """MUST be overridden by subclasses"""
        pass
```

**3. Inheritance**:
```python
# All piece classes inherit from Piece
class Queen(Piece):
    def get_valid_moves(self, board):
        # Queen = Rook + Bishop moves
        moves = []
        moves.extend(self._get_rook_moves(board))
        moves.extend(self._get_bishop_moves(board))
        return moves
```

**4. Polymorphism**:
```python
# Same method exhibits different behaviors
def get_all_legal_moves(board, color):
    moves = []
    for piece in board.get_pieces(color):
        # Each piece type uses its own get_legal_moves() method
        # Correct method called at runtime (dynamic dispatch)
        moves.extend(piece.get_legal_moves(board))
    return moves
```

**5. Composition**:
```python
class Game:
    def __init__(self):
        self._board = Board()              # HAS-A relationship
        self._ai = ChessAI()               # HAS-A relationship
        self._move_history = []            # HAS-A relationship

class ModernChessRenderer:
    def __init__(self, screen):
        self._anim_manager = AnimationManager()  # HAS-A relationship
        self._button_manager = ButtonManager()   # HAS-A relationship
```

#### Design Patterns

**1. Template Method Pattern**:
```python
class Piece(ABC):
    def get_legal_moves(self, board):
        """Template method - algorithm skeleton"""
        valid_moves = self.get_valid_moves(board)  # Abstract method
        legal_moves = [
            move for move in valid_moves
            if board._is_move_legal(self, move)    # Common validation
        ]
        return legal_moves
```

**2. Strategy Pattern**:
```python
class ChessAI:
    def __init__(self, color, difficulty=Difficulty.MEDIUM):
        self._difficulty = difficulty  # Strategy selection

    def get_best_move(self, board):
        if self._difficulty == Difficulty.EASY:
            return self._get_random_move(board)  # Random strategy
        else:
            return self._minimax_move(board)     # Minimax strategy
```

**3. Facade Pattern**:
```python
class Game:
    """Hides complex subsystems behind simple interface"""
    def make_move(self, row, col, promotion_type=None):
        # Coordinates Board, validation, AI systems
        if self._game_state != GameState.PLAYING:
            return False

        if not self.selected_piece:
            return False

        # Complex internal logic behind simple API
        success = self._board.move_piece(...)
        if success:
            self._update_game_state()
            self._check_game_over()
        return success
```

**4. Factory Pattern**:
```python
class Board:
    def _create_piece(self, piece_type, color, position):
        """Factory method - piece creation"""
        if piece_type == PieceType.PAWN:
            return Pawn(color, position)
        elif piece_type == PieceType.ROOK:
            return Rook(color, position)
        # ... other piece types
```

**5. Observer Pattern (Implicit)**:
```python
class Game:
    def _update_game_state(self):
        """Related components update when state changes"""
        if self._board.is_king_in_check(self.current_turn):
            self._game_state = GameState.CHECK
        # Renderer reads this state and updates UI
```

### UML Class Diagram

```mermaid
classDiagram
    %% Abstract Base Class
    class Piece {
        <<abstract>>
        -_color: PieceColor
        -_position: Tuple[int, int]
        -_has_moved: bool
        -_piece_type: PieceType
        +get_valid_moves(board)* List~Tuple~
        +get_legal_moves(board) List~Tuple~
        +color() PieceColor
        +position() Tuple
        +has_moved() bool
    }

    %% Concrete Pieces
    class Pawn {
        -_en_passant_vulnerable: bool
        +get_valid_moves(board) List~Tuple~
        -_can_move_forward(board, steps) bool
        -_can_capture_diagonally(board) List~Tuple~
        -_can_en_passant(board) List~Tuple~
    }

    class Rook {
        +get_valid_moves(board) List~Tuple~
        -_get_line_moves(board, directions) List~Tuple~
    }

    class Knight {
        +get_valid_moves(board) List~Tuple~
    }

    class Bishop {
        +get_valid_moves(board) List~Tuple~
        -_get_diagonal_moves(board) List~Tuple~
    }

    class Queen {
        +get_valid_moves(board) List~Tuple~
        -_get_rook_moves(board) List~Tuple~
        -_get_bishop_moves(board) List~Tuple~
    }

    class King {
        +get_valid_moves(board) List~Tuple~
        -_can_castle_kingside(board) bool
        -_can_castle_queenside(board) bool
    }

    %% Board Management
    class Board {
        -_grid: List~List~
        -_captured_pieces: List~Piece~
        -_last_move: Tuple
        +get_piece(row, col) Piece
        +set_piece(row, col, piece)
        +move_piece(from_pos, to_pos) bool
        +get_all_pieces(color) List~Piece~
        +is_king_in_check(color) bool
        +is_checkmate(color) bool
        +is_stalemate(color) bool
        -_is_square_under_attack(pos, color) bool
        -_is_move_legal(piece, target) bool
        -_find_king(color) Tuple
    }

    %% Game Logic
    class Game {
        -_board: Board
        -_ai: ChessAI
        -_current_turn: PieceColor
        -_game_state: GameState
        -_selected_piece: Piece
        -_valid_moves: List~Tuple~
        -_player_color: PieceColor
        -_move_history: List
        +select_piece(row, col) bool
        +make_move(row, col) bool
        +make_ai_move() Tuple
        +is_game_over() bool
        +reset()
        -_update_game_state()
        -_switch_turn()
    }

    %% AI Engine
    class ChessAI {
        -_color: PieceColor
        -_difficulty: Difficulty
        -_nodes_evaluated: int
        +get_best_move(board) Tuple
        -_minimax(board, depth, alpha, beta, maximizing) int
        -_evaluate_board(board) int
        -_get_piece_value(piece) int
        -_get_position_value(piece) int
        -_get_mobility_bonus(board, color) int
    }

    %% Rendering System
    class ModernChessRenderer {
        -_screen: Surface
        -_anim_manager: AnimationManager
        -_button_manager: ButtonManager
        -_colors: dict
        +render(game, mouse_pos)
        +animate_move(from_pos, to_pos, is_capture)
        +update(dt)
        -_draw_board()
        -_draw_pieces(game)
        -_draw_captured_pieces(game)
        -_draw_ui_buttons()
        -_draw_piece_modern_fallback(piece, x, y)
    }

    %% Animation System
    class AnimationManager {
        -piece_animations: dict
        -scale_animations: dict
        -particle_system: ParticleSystem
        +animate_piece_move(key, start, end, duration)
        +animate_piece_scale(key, start_scale, end_scale)
        +emit_capture_effect(x, y)
        +update(dt)
        +is_animating() bool
    }

    class ParticleSystem {
        -particles: List~Particle~
        +emit_burst(x, y, count, color)
        +emit_trail(x, y, count, color)
        +update(dt)
        +render(surface)
    }

    class Particle {
        +x: float
        +y: float
        +vx: float
        +vy: float
        +lifetime: float
        +color: Tuple
        +size: float
        +update(dt)
        +is_alive() bool
    }

    %% Enums
    class PieceColor {
        <<enumeration>>
        WHITE
        BLACK
        +opposite() PieceColor
    }

    class PieceType {
        <<enumeration>>
        PAWN
        ROOK
        KNIGHT
        BISHOP
        QUEEN
        KING
    }

    class GameState {
        <<enumeration>>
        PLAYING
        CHECK
        CHECKMATE
        STALEMATE
    }

    class Difficulty {
        <<enumeration>>
        EASY
        MEDIUM
        HARD
    }

    %% Relationships - Inheritance
    Piece <|-- Pawn
    Piece <|-- Rook
    Piece <|-- Knight
    Piece <|-- Bishop
    Piece <|-- Queen
    Piece <|-- King

    %% Relationships - Composition (Strong ownership)
    Game *-- Board
    Game *-- ChessAI
    ModernChessRenderer *-- AnimationManager
    AnimationManager *-- ParticleSystem
    ParticleSystem *-- Particle

    %% Relationships - Aggregation (Weak ownership)
    Board o-- Piece
    Game o-- Piece

    %% Relationships - Association
    Game --> GameState
    Game --> PieceColor
    ChessAI --> Difficulty
    Piece --> PieceColor
    Piece --> PieceType
    ChessAI ..> Board : uses
    ModernChessRenderer ..> Game : uses
    Board ..> Piece : manages

    %% Relationships - Dependency
    Pawn ..> Board : depends on
    Rook ..> Board : depends on
    Knight ..> Board : depends on
    Bishop ..> Board : depends on
    Queen ..> Board : depends on
    King ..> Board : depends on
```

### UML Sequence Diagram - Game Flow

```mermaid
sequenceDiagram
    actor Player
    participant Main as ChessGame
    participant Game as Game
    participant Board as Board
    participant Piece as Piece
    participant AI as ChessAI
    participant Renderer as ModernChessRenderer
    participant Anim as AnimationManager

    Player->>Main: Click on piece (row, col)
    Main->>Game: select_piece(row, col)
    Game->>Board: get_piece(row, col)
    Board-->>Game: Returns Piece object
    Game->>Piece: get_legal_moves(board)
    Piece->>Piece: get_valid_moves(board)
    Piece->>Board: _is_move_legal(piece, move)
    Board-->>Piece: Returns legal status
    Piece-->>Game: Returns List[moves]
    Game-->>Main: Returns True (piece selected)
    Main->>Renderer: animate_piece_selection(pos)
    Renderer->>Anim: animate_piece_scale(key, 1.0, 1.2)

    Note over Player,Anim: Player selects destination

    Player->>Main: Click on destination (row, col)
    Main->>Game: make_move(row, col)
    Game->>Board: move_piece(from_pos, to_pos)
    Board->>Board: Validate move is legal
    Board->>Board: Execute move (update grid)
    Board->>Board: Check special moves (castling, en passant)
    Board-->>Game: Returns True (success)
    Game->>Game: _update_game_state()
    Game->>Board: is_king_in_check(opponent_color)
    Board-->>Game: Returns check status
    Game->>Game: _switch_turn()
    Game-->>Main: Returns True

    Main->>Renderer: animate_move(from, to, is_capture)
    Renderer->>Anim: animate_piece_move(key, start, end, 0.6s)

    alt If capture occurred
        Renderer->>Anim: emit_capture_effect(x, y)
        Anim->>Anim: Create 30 particles with physics
    end

    Note over Main,Anim: Animation plays (0.6 seconds)

    loop Every frame
        Main->>Renderer: update(dt)
        Renderer->>Anim: update(dt)
        Anim->>Anim: Update particle physics
        Anim->>Anim: Update piece positions
        Main->>Renderer: render(game, mouse_pos)
        Renderer->>Renderer: Draw board, pieces, UI
    end

    Note over AI: AI's turn begins

    Main->>Game: is_ai_turn()
    Game-->>Main: True
    Main->>Game: make_ai_move()
    Game->>AI: get_best_move(board)
    AI->>AI: _minimax(board, depth, alpha, beta, True)

    loop Recursive tree search
        AI->>Board: Generate all legal moves
        AI->>AI: Evaluate positions
        AI->>AI: Alpha-Beta pruning
    end

    AI-->>Game: Returns (best_from, best_to)
    Game->>Board: move_piece(best_from, best_to)
    Board-->>Game: Success
    Game->>Game: _update_game_state()
    Game-->>Main: Returns (from_pos, to_pos)

    Main->>Renderer: animate_move(from, to, is_capture)
    Renderer->>Anim: animate_piece_move(...)

    alt If game over (checkmate/stalemate)
        Game->>Board: is_checkmate(color)
        Board-->>Game: True
        Game->>Game: Set game_state = CHECKMATE
        Main->>Renderer: draw_game_over_overlay(game)
    end
```

### Class Relationship Types

**1. Inheritance - "IS-A"**:
- `Pawn IS-A Piece`
- `Queen IS-A Piece`
- All concrete piece classes inherit from `Piece` abstract class

**2. Composition - "HAS-A" (Strong)**:
- `Game HAS-A Board` (Board deleted if Game is deleted)
- `Game HAS-A ChessAI` (Strong ownership)
- `ModernChessRenderer HAS-A AnimationManager`

**3. Aggregation - "HAS-A" (Weak)**:
- `Board HAS-A Piece[]` (Pieces can exist independently of Board)
- Pieces can exist independently from Board

**4. Association**:
- `Game` → `GameState` (Game has a state)
- `ChessAI` → `Difficulty` (AI has a difficulty level)

**5. Dependency**:
- `ChessAI` depends on `Board` (AI affected if Board changes)
- `ModernChessRenderer` depends on `Game` (Needs game state to render)

### Architecture Layers

```
┌─────────────────────────────────────────────────┐
│         Presentation Layer (UI)                  │
│  - ModernChessRenderer                           │
│  - AnimationManager, ParticleSystem              │
│  - Event handling (ChessGame main loop)          │
└─────────────────┬───────────────────────────────┘
                  │ uses
┌─────────────────▼───────────────────────────────┐
│         Application Layer (Logic)                │
│  - Game (Orchestration & Flow Control)           │
│  - ChessAI (Decision Making)                     │
└─────────────────┬───────────────────────────────┘
                  │ uses
┌─────────────────▼───────────────────────────────┐
│         Domain Layer (Core Business Logic)       │
│  - Board (State Management & Validation)         │
│  - Piece (Abstract), Pawn, Rook, etc.            │
│  - Move validation, Check detection              │
└─────────────────┬───────────────────────────────┘
                  │ uses
┌─────────────────▼───────────────────────────────┐
│         Infrastructure Layer                     │
│  - Constants (PieceType, PieceColor, etc.)       │
│  - Configuration values                          │
│  - Utility functions                             │
└─────────────────────────────────────────────────┘
```

**Layer Principles**:
- Higher layers can depend on lower layers
- Lower layers don't know about upper layers (Dependency Inversion)
- Each layer focuses on its own responsibility (Separation of Concerns)

### AI Implementation

The AI uses the **Minimax algorithm with Alpha-Beta pruning**:

- **Minimax**: Explores the game tree to find optimal moves
- **Alpha-Beta Pruning**: Optimizes search by pruning branches that won't affect the final decision
- **Evaluation Function**: Considers material advantage and positional play using piece-square tables

## Optional: Adding Piece Images

By default, the game renders pieces using **professional custom-drawn shapes** (pygame.draw shapes for each piece type). If you prefer, you can use custom PNG images instead:

1. Create a folder named `assets` in the project root (already exists)
2. Add PNG images for each piece with the following names:
   - `white_pawn.png`, `white_rook.png`, `white_knight.png`, etc.
   - `black_pawn.png`, `black_rook.png`, `black_knight.png`, etc.
3. Recommended image size: 70x70 pixels (will be auto-scaled to fit)

The game will automatically detect and use these images if they exist.

## Cross-Platform Compatibility

The code is designed to be cross-platform:

- Uses `os.path.join()` for file paths
- Pygame handles platform-specific differences
- No platform-specific dependencies

## Development

### Running Tests

To extend the game with tests, you can add a `tests/` directory:

```bash
pytest tests/
```

### Code Style

The project follows PEP 8 conventions. To check code style:

```bash
pip install flake8
flake8 .
```

## Troubleshooting

### Issue: Pygame window doesn't appear on Fedora

Try installing SDL dependencies:
```bash
sudo dnf install SDL2 SDL2_image SDL2_mixer SDL2_ttf
```

### Issue: "No module named pygame"

Make sure your virtual environment is activated and pygame is installed:
```bash
source venv/bin/activate
pip install pygame
```

### Issue: Game runs slowly

Try reducing the AI difficulty level (press 1 for Easy mode).

## License

This project is provided as-is for educational and personal use.

## Credits

Built with:
- **Python 3**: Programming language
- **Pygame**: Graphics and input handling
- **Minimax Algorithm**: Classic AI algorithm for game playing

---

Enjoy playing chess! 🎮♟️

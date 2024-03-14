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

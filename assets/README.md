# Chess Piece Images

This folder is for chess piece images (optional).

## Image Requirements

The game will look for the following PNG files in this directory:

### White Pieces
- `white_pawn.png`
- `white_rook.png`
- `white_knight.png`
- `white_bishop.png`
- `white_queen.png`
- `white_king.png`

### Black Pieces
- `black_pawn.png`
- `black_rook.png`
- `black_knight.png`
- `black_bishop.png`
- `black_queen.png`
- `black_king.png`

## Image Specifications

- **Format**: PNG with transparency (recommended)
- **Size**: Any size (will be auto-scaled to 70x70 pixels)
- **Recommended Size**: 70x70 or 128x128 pixels for best quality
- **Style**: Use any style you prefer (classic, modern, minimalist, etc.)

## Where to Get Images

You can:
1. Create your own images
2. Download free chess piece sets from:
   - [Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:SVG_chess_pieces)
   - [OpenGameArt.org](https://opengameart.org/)
   - [itch.io](https://itch.io/game-assets/free)

3. Convert SVG to PNG using tools like:
   - Inkscape
   - GIMP
   - Online converters

## Fallback Rendering

If images are not found, the game will automatically render pieces using simple shapes and text labels. This is functional but less visually appealing.

## Example

To use Wikimedia Commons chess pieces:

1. Visit: https://commons.wikimedia.org/wiki/Category:SVG_chess_pieces
2. Download SVG files for each piece
3. Convert to PNG (70x70 or larger)
4. Rename to match the filenames above
5. Place in this directory

The game will automatically detect and use them on next run!

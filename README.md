# CLI Chess Game

A command-line chess game built with Python using the `python-chess` library.

## Features

- Full chess gameplay with standard rules
- Move validation and game state checking
- Standard algebraic notation for moves
- Resignation option
- Help system with move examples
- In-place board updates (board refreshes in place instead of scrolling)

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Start a new game
```bash
python chess_cli.py start
```

## Commands

- `start`: Start a new chess game
- `resign`: Used during gameplay to resign

## Gameplay

### Making Moves
Enter moves using standard algebraic notation:
- `e4` - Move pawn to e4
- `Nf3` - Move knight to f3
- `Bb5` - Move bishop to b5
- `O-O` - Castle kingside
- `O-O-O` - Castle queenside
- `exd5` - Pawn captures
- `e8=Q` - Pawn promotion

### Special Commands During Game
- `resign` - Resign the current game
- `help` - Show move notation help

## Game End Conditions

The game ends when:
- Checkmate
- Stalemate
- Draw by insufficient material
- Draw by 75-move rule
- Draw by fivefold repetition
- Player resigns

## Examples

```bash
# Start a new chess game
python chess_cli.py start
```

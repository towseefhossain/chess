# Example of how to use the chess library

from chess.board import Board
from chess.engine import Engine

def main():
    # Initialize the chess board
    board = Board()
    engine = Engine()

    # Display the initial board state
    print("Initial Board:")
    print(board)

    # Example position in standard notation
    position = "e2e4"  # Move a pawn from e2 to e4

    # Make the move
    if board.is_valid_move(position):
        board.make_move(position)
        print(f"After move {position}:")
        print(board)

        # Get a plausible response from the engine
        response = engine.get_response(board)
        print(f"Plausible response: {response}")
    else:
        print(f"Invalid move: {position}")

if __name__ == "__main__":
    main()
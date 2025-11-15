#!/usr/bin/env python3
"""
CLI Chess Application using python-chess library
"""

import argparse
import os
import chess
from typing import Optional


class ChessGame:
    """Main chess game class"""
    
    def __init__(self):
        self.board = chess.Board()
        self.game_over = False
        self.winner = None
        self.first_display = True
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def move_cursor_up(self, lines: int):
        """Move cursor up by specified number of lines"""
        print(f"\033[{lines}A", end="")
    
    def clear_lines(self, lines: int):
        """Clear specified number of lines from current position"""
        for _ in range(lines):
            print("\033[K\033[1A", end="")
        print("\033[K", end="")
    
    def display_board(self):
        """Display the current board position"""
        if not self.first_display:
            # Calculate lines to clear: board (8) + borders (2) + turn (1) + empty line (1)
            lines_to_clear = 15
            self.clear_lines(lines_to_clear)
        
        print("\n" + "="*50)
        print(self.board)
        print("="*50)
        print(f"Turn: {'White' if self.board.turn == chess.WHITE else 'Black'}")
        print()
        
        self.first_display = False
    
    def get_move_input(self, error_msg: str = "") -> Optional[str]:
        """Get move input from the player"""
        player_color = "White" if self.board.turn == chess.WHITE else "Black"
        
        while True:
            try:
                prompt = f"{player_color} to move (enter move in algebraic notation, 'resign' to resign, 'help' for help): "
                if error_msg:
                    prompt = f"{error_msg}\n{prompt}"
                
                move_input = input(prompt).strip()
                
                if move_input.lower() == 'resign':
                    return 'resign'
                elif move_input.lower() == 'help':
                    self.show_help()
                    # After showing help, redisplay the board
                    self.display_board()
                    continue
                elif move_input == '':
                    continue
                else:
                    return move_input
                    
            except (EOFError, KeyboardInterrupt):
                print("\nGame interrupted by user.")
                return 'resign'
    
    def show_help(self):
        """Show help information"""
        self.clear_screen()
        print("="*50)
        print("HELP - Chess Move Notation")
        print("="*50)
        print("Examples of valid moves:")
        print("  e4      - Move pawn to e4")
        print("  Nf3     - Move knight to f3")
        print("  Bb5     - Move bishop to b5")
        print("  Qh5     - Move queen to h5")
        print("  Rd1     - Move rook to d1")
        print("  Kf1     - Move king to f1")
        print("  O-O     - Castle kingside")
        print("  O-O-O   - Castle queenside")
        print("  exd5    - Pawn on e-file captures on d5")
        print("  Nxe4    - Knight captures on e4")
        print("  e8=Q    - Pawn promotion to queen")
        print("\nSpecial commands:")
        print("  resign  - Resign the game")
        print("  help    - Show this help")
        print("="*50)
        input("\nPress Enter to return to the game...")
        self.clear_screen()
        self.first_display = True  # Force full redisplay
    
    def make_move(self, move_str: str) -> tuple[bool, str]:
        """Attempt to make a move"""
        try:
            move = self.board.parse_san(move_str)
            if move in self.board.legal_moves:
                self.board.push(move)
                return True, ""
            else:
                return False, f"Illegal move: {move_str}"
        except ValueError:
            return False, f"Invalid move format: {move_str}"
    
    def check_game_end(self) -> tuple[bool, str]:
        """Check if the game has ended"""
        if self.board.is_checkmate():
            winner = "Black" if self.board.turn == chess.WHITE else "White"
            self.game_over = True
            self.winner = winner
            return True, f"Checkmate! {winner} wins!"
        elif self.board.is_stalemate():
            self.game_over = True
            return True, "Stalemate! Game is a draw."
        elif self.board.is_insufficient_material():
            self.game_over = True
            return True, "Draw by insufficient material!"
        elif self.board.is_seventyfive_moves():
            self.game_over = True
            return True, "Draw by 75-move rule!"
        elif self.board.is_fivefold_repetition():
            self.game_over = True
            return True, "Draw by fivefold repetition!"
        
        check_msg = ""
        if self.board.is_check():
            player = "White" if self.board.turn == chess.WHITE else "Black"
            check_msg = f"{player} is in check!"
        
        return False, check_msg
    

    
    def resign(self) -> str:
        """Handle resignation"""
        winner = "Black" if self.board.turn == chess.WHITE else "White"
        resigning_player = "White" if self.board.turn == chess.WHITE else "Black"
        self.game_over = True
        self.winner = winner
        return f"{resigning_player} resigns. {winner} wins!"
    
    def play(self):
        """Main game loop"""
        print("Welcome to CLI Chess!")
        print("Enter moves in standard algebraic notation (e.g., e4, Nf3, Bb5)")
        print("Type 'resign' to resign, 'help' for help\n")
        
        while not self.game_over:
            self.display_board()
            
            error_msg = ""
            while True:
                # Get move input
                move_input = self.get_move_input(error_msg)
                
                if move_input == 'resign':
                    resign_msg = self.resign()
                    print(f"\n{resign_msg}")
                    break
                
                # Try to make the move
                move_success, error_msg = self.make_move(move_input)
                
                if move_success:
                    # Check for game end conditions
                    game_ended, end_msg = self.check_game_end()
                    if game_ended:
                        # Display final board position
                        self.display_board()
                        print(f"\n{end_msg}")
                        break
                    elif end_msg:  # Check message
                        # Will be displayed with the next board update
                        pass
                    break
                
                # Invalid move - show error and try again
            
            if move_input == 'resign':
                break
        
        # Final board display
        if not self.game_over:
            self.display_board()
        
        print("\nGame Over!")
        if self.winner:
            print(f"Winner: {self.winner}")


def main():
    """Main function to handle command line arguments"""
    parser = argparse.ArgumentParser(description='CLI Chess Game')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Start command
    start_parser = subparsers.add_parser('start', help='Start a new chess game')
    
    # Resign command (handled during game)
    subparsers.add_parser('resign', help='Resign the current game (use during gameplay)')
    
    args = parser.parse_args()
    
    if args.command == 'start':
        game = ChessGame()
        game.play()
        
    elif args.command == 'resign':
        print("The 'resign' command is used during gameplay, not as a command line argument.")
        print("To start a new game, use: python chess_cli.py start")
        
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
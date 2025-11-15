import unittest
from chess.pieces import Pawn, Rook, Knight, Bishop, Queen, King

class TestPieces(unittest.TestCase):

    def setUp(self):
        self.pawn = Pawn()
        self.rook = Rook()
        self.knight = Knight()
        self.bishop = Bishop()
        self.queen = Queen()
        self.king = King()

    def test_pawn_moves(self):
        # Test pawn movement
        self.assertTrue(self.pawn.is_valid_move((1, 0), (2, 0)))  # Move forward
        self.assertFalse(self.pawn.is_valid_move((1, 0), (3, 0)))  # Invalid move

    def test_rook_moves(self):
        # Test rook movement
        self.assertTrue(self.rook.is_valid_move((0, 0), (0, 5)))  # Move horizontally
        self.assertTrue(self.rook.is_valid_move((0, 0), (5, 0)))  # Move vertically
        self.assertFalse(self.rook.is_valid_move((0, 0), (1, 1)))  # Invalid move

    def test_knight_moves(self):
        # Test knight movement
        self.assertTrue(self.knight.is_valid_move((1, 0), (2, 2)))  # L-shape move
        self.assertFalse(self.knight.is_valid_move((1, 0), (1, 1)))  # Invalid move

    def test_bishop_moves(self):
        # Test bishop movement
        self.assertTrue(self.bishop.is_valid_move((2, 2), (4, 4)))  # Diagonal move
        self.assertFalse(self.bishop.is_valid_move((2, 2), (2, 3)))  # Invalid move

    def test_queen_moves(self):
        # Test queen movement
        self.assertTrue(self.queen.is_valid_move((3, 3), (3, 7)))  # Horizontal move
        self.assertTrue(self.queen.is_valid_move((3, 3), (7, 3)))  # Vertical move
        self.assertTrue(self.queen.is_valid_move((3, 3), (5, 5)))  # Diagonal move
        self.assertFalse(self.queen.is_valid_move((3, 3), (4, 5)))  # Invalid move

    def test_king_moves(self):
        # Test king movement
        self.assertTrue(self.king.is_valid_move((4, 4), (4, 5)))  # Move one square
        self.assertFalse(self.king.is_valid_move((4, 4), (6, 6)))  # Invalid move

if __name__ == '__main__':
    unittest.main()
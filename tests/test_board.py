import unittest
from chess.board import Board

class TestBoard(unittest.TestCase):

    def setUp(self):
        self.board = Board()
        self.board.setup_initial_position()

    def test_initial_position(self):
        self.assertEqual(str(self.board), 
                         "r n b q k b n r\n"
                         "p p p p p p p p\n"
                         ". . . . . . . .\n"
                         ". . . . . . . .\n"
                         ". . . . . . . .\n"
                         ". . . . . . . .\n"
                         "P P P P P P P P\n"
                         "R N B Q K B N R")

    def test_move_validation(self):
        self.assertTrue(self.board.is_valid_move("e2", "e4"))
        self.assertFalse(self.board.is_valid_move("e2", "e5"))

    def test_move_execution(self):
        self.board.move("e2", "e4")
        self.assertEqual(str(self.board), 
                         "r n b q k b n r\n"
                         "p p p p p p p p\n"
                         ". . . . . . . .\n"
                         ". . . . P . . .\n"
                         ". . . . . . . .\n"
                         ". . . . . . . .\n"
                         "P P P P . P P P\n"
                         "R N B Q K B N R")

if __name__ == '__main__':
    unittest.main()
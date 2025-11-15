import unittest
from chess.notation import parse_move, generate_move_notation

class TestNotation(unittest.TestCase):

    def test_parse_move(self):
        # Test parsing a standard move notation
        position = "e2e4"
        expected_output = ("e2", "e4")
        self.assertEqual(parse_move(position), expected_output)

    def test_generate_move_notation(self):
        # Test generating standard move notation from a move
        start_square = "e2"
        end_square = "e4"
        expected_output = "e2e4"
        self.assertEqual(generate_move_notation(start_square, end_square), expected_output)

    def test_invalid_move(self):
        # Test handling of an invalid move notation
        position = "invalid_move"
        with self.assertRaises(ValueError):
            parse_move(position)

    def test_edge_case(self):
        # Test an edge case for move notation
        position = "h7h8=Q"
        expected_output = ("h7", "h8", "Q")
        self.assertEqual(parse_move(position), expected_output)

if __name__ == '__main__':
    unittest.main()
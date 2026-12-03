import unittest

from tic_tac_toe.game import AI, HUMAN, TicTacToeGame, find_winner, get_best_move


class WinnerDetectionTests(unittest.TestCase):
    def test_detects_rows_columns_and_diagonals(self) -> None:
        winning_boards = (
            [HUMAN, HUMAN, HUMAN, AI, None, AI, None, None, None],
            [HUMAN, AI, None, HUMAN, AI, None, HUMAN, None, AI],
            [HUMAN, AI, AI, None, HUMAN, None, AI, None, HUMAN],
        )
        for board in winning_boards:
            with self.subTest(board=board):
                self.assertEqual(find_winner(board), HUMAN)

    def test_non_winning_board_has_no_winner(self) -> None:
        self.assertIsNone(find_winner([HUMAN, AI, HUMAN, HUMAN, AI, AI, AI, HUMAN, HUMAN]))


class GameStateTests(unittest.TestCase):
    def test_x_starts_and_turns_alternate(self) -> None:
        game = TicTacToeGame()
        self.assertEqual(game.current_player, HUMAN)
        self.assertTrue(game.play_move(0))
        self.assertEqual(game.current_player, AI)
        self.assertTrue(game.play_move(4))
        self.assertEqual(game.current_player, HUMAN)

    def test_rejects_occupied_out_of_range_and_terminal_moves(self) -> None:
        game = TicTacToeGame()
        self.assertFalse(game.play_move(-1))
        self.assertFalse(game.play_move(9))
        self.assertTrue(game.play_move(0))
        self.assertFalse(game.play_move(0))

        won_game = TicTacToeGame()
        won_game.board = [HUMAN, HUMAN, None, AI, AI, None, None, None, None]
        won_game.current_player = HUMAN
        self.assertTrue(won_game.play_move(2))
        self.assertFalse(won_game.play_move(5))
        self.assertEqual(won_game.winner, HUMAN)

    def test_detects_a_draw(self) -> None:
        game = TicTacToeGame()
        game.board = [HUMAN, AI, HUMAN, HUMAN, AI, AI, AI, HUMAN, HUMAN]
        self.assertTrue(game.is_draw)
        self.assertTrue(game.is_over)
        self.assertIsNone(game.winner)


class MinimaxTests(unittest.TestCase):
    def test_takes_immediate_win(self) -> None:
        board = [AI, AI, None, HUMAN, HUMAN, None, None, None, None]
        self.assertEqual(get_best_move(board), 2)

    def test_blocks_immediate_human_win(self) -> None:
        board = [HUMAN, HUMAN, None, AI, None, None, None, AI, None]
        self.assertEqual(get_best_move(board), 2)

    def test_returns_none_for_finished_game(self) -> None:
        self.assertIsNone(get_best_move([AI, AI, AI, HUMAN, HUMAN, None, None, None, None]))
        self.assertIsNone(get_best_move([HUMAN, AI, HUMAN, HUMAN, AI, AI, AI, HUMAN, HUMAN]))

    def test_rejects_a_board_with_invalid_size_or_marks(self) -> None:
        with self.assertRaises(ValueError):
            get_best_move([None] * 8)
        with self.assertRaises(ValueError):
            get_best_move([None] * 8 + ["Z"])

    def test_ai_never_loses_against_any_human_play(self) -> None:
        def explore(board: list[str | None], turn: str) -> bool:
            winner = find_winner(board)
            if winner is not None:
                return winner != HUMAN
            if all(cell is not None for cell in board):
                return True

            if turn == AI:
                move = get_best_move(board)
                assert move is not None
                board[move] = AI
                result = explore(board, HUMAN)
                board[move] = None
                return result

            for move, cell in enumerate(board):
                if cell is None:
                    board[move] = HUMAN
                    result = explore(board, AI)
                    board[move] = None
                    if not result:
                        return False
            return True

        self.assertTrue(explore([None] * 9, HUMAN))


if __name__ == "__main__":
    unittest.main()

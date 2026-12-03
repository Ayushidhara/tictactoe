"""Game rules and an optimal Minimax opponent for Tic-Tac-Toe."""

from __future__ import annotations

from typing import TypeAlias

Cell: TypeAlias = str | None
Board: TypeAlias = list[Cell]

HUMAN = "X"
AI = "O"
WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def find_winner(board: Board) -> str | None:
    """Return the winning mark, or None when the position has no winner."""
    for first, second, third in WINNING_LINES:
        mark = board[first]
        if mark is not None and mark == board[second] == board[third]:
            return mark
    return None


def _evaluate(board: Board, depth: int) -> int | None:
    """Score a finished position, preferring quick wins and delayed losses."""
    winner = find_winner(board)
    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    if all(cell is not None for cell in board):
        return 0
    return None


def _minimax(
    board: Board,
    depth: int,
    maximizing: bool,
    alpha: float,
    beta: float,
) -> int:
    score = _evaluate(board, depth)
    if score is not None:
        return score

    mark = AI if maximizing else HUMAN
    best_score = float("-inf") if maximizing else float("inf")

    for index, cell in enumerate(board):
        if cell is not None:
            continue

        board[index] = mark
        score = _minimax(board, depth + 1, not maximizing, alpha, beta)
        board[index] = None

        if maximizing:
            best_score = max(best_score, score)
            alpha = max(alpha, best_score)
        else:
            best_score = min(best_score, score)
            beta = min(beta, best_score)

        if beta <= alpha:
            break

    return int(best_score)


def get_best_move(board: Board) -> int | None:
    """Return the optimal empty-cell index for O, or None if the game is over."""
    if len(board) != 9:
        raise ValueError("A Tic-Tac-Toe board must contain exactly 9 cells.")
    if any(cell not in (None, HUMAN, AI) for cell in board):
        raise ValueError("Board cells must be None, 'X', or 'O'.")
    if find_winner(board) is not None or all(cell is not None for cell in board):
        return None

    best_score = float("-inf")
    best_move: int | None = None
    alpha = float("-inf")
    beta = float("inf")

    for index, cell in enumerate(board):
        if cell is not None:
            continue

        board[index] = AI
        score = _minimax(board, 1, False, alpha, beta)
        board[index] = None

        if score > best_score:
            best_score = score
            best_move = index
        alpha = max(alpha, best_score)

    return best_move


class TicTacToeGame:
    """Mutable game state with X starting and O controlled by the AI."""

    def __init__(self) -> None:
        self.board: Board = [None] * 9
        self.current_player = HUMAN

    @property
    def winner(self) -> str | None:
        return find_winner(self.board)

    @property
    def is_draw(self) -> bool:
        return self.winner is None and all(cell is not None for cell in self.board)

    @property
    def is_over(self) -> bool:
        return self.winner is not None or self.is_draw

    def play_move(self, index: int) -> bool:
        """Play the current player's move; return False for an invalid move."""
        if not isinstance(index, int) or not 0 <= index < 9:
            return False
        if self.is_over or self.board[index] is not None:
            return False

        self.board[index] = self.current_player
        if not self.is_over:
            self.current_player = AI if self.current_player == HUMAN else HUMAN
        return True

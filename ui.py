"""Tkinter user interface for the Tic-Tac-Toe game."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from tic_tac_toe.game import AI, HUMAN, TicTacToeGame, get_best_move


class TicTacToeApp:
    """Window and event handling for a human-versus-AI game."""

    COLORS = {
        "background": "#101827",
        "panel": "#182337",
        "cell": "#223149",
        "cell_hover": "#2b3d58",
        "text": "#f4f7fb",
        "muted": "#a8b4c7",
        "accent": "#55d6be",
        "human": "#71b7ff",
        "ai": "#ff8c9b",
    }

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic-Tac-Toe | Minimax AI")
        self.root.configure(bg=self.COLORS["background"])
        self.root.resizable(False, False)
        self.game = TicTacToeGame()
        self.scores = {HUMAN: 0, AI: 0, "draws": 0}
        self.buttons: list[tk.Button] = []
        self._build_ui()
        self._refresh_board()

    def _build_ui(self) -> None:
        self.root.option_add("*Font", "Segoe UI 11")
        container = tk.Frame(self.root, bg=self.COLORS["background"], padx=28, pady=24)
        container.pack()

        tk.Label(
            container,
            text="TIC-TAC-TOE",
            bg=self.COLORS["background"],
            fg=self.COLORS["text"],
            font=("Segoe UI", 22, "bold"),
        ).pack()
        tk.Label(
            container,
            text="Can you avoid a draw against the Minimax AI?",
            bg=self.COLORS["background"],
            fg=self.COLORS["muted"],
            font=("Segoe UI", 10),
        ).pack(pady=(3, 18))

        score_panel = tk.Frame(container, bg=self.COLORS["panel"], padx=16, pady=11)
        score_panel.pack(fill="x", pady=(0, 14))
        self.score_labels: dict[str, tk.Label] = {}
        for column, (key, title) in enumerate(
            ((HUMAN, "YOU (X)"), ("draws", "DRAWS"), (AI, "AI (O)"))
        ):
            score_panel.grid_columnconfigure(column, weight=1)
            tk.Label(
                score_panel,
                text=title,
                bg=self.COLORS["panel"],
                fg=self.COLORS["muted"],
                font=("Segoe UI", 9, "bold"),
            ).grid(row=0, column=column, padx=13)
            label = tk.Label(
                score_panel,
                text="0",
                bg=self.COLORS["panel"],
                fg=self.COLORS["text"],
                font=("Segoe UI", 18, "bold"),
            )
            label.grid(row=1, column=column, pady=(2, 0))
            self.score_labels[key] = label

        self.status_label = tk.Label(
            container,
            text="",
            bg=self.COLORS["background"],
            fg=self.COLORS["accent"],
            font=("Segoe UI", 12, "bold"),
            height=2,
        )
        self.status_label.pack()

        board_frame = tk.Frame(container, bg=self.COLORS["background"])
        board_frame.pack(pady=(0, 18))
        for row in range(3):
            board_frame.grid_rowconfigure(row, weight=1)
            board_frame.grid_columnconfigure(row, weight=1)
            for column in range(3):
                index = row * 3 + column
                button = tk.Button(
                    board_frame,
                    text="",
                    width=4,
                    height=2,
                    bg=self.COLORS["cell"],
                    activebackground=self.COLORS["cell_hover"],
                    fg=self.COLORS["text"],
                    activeforeground=self.COLORS["text"],
                    relief="flat",
                    bd=0,
                    font=("Segoe UI", 30, "bold"),
                    cursor="hand2",
                    command=lambda move=index: self._on_cell_click(move),
                )
                button.grid(row=row, column=column, padx=5, pady=5, ipadx=8, ipady=3)
                self.buttons.append(button)

        controls = tk.Frame(container, bg=self.COLORS["background"])
        controls.pack(fill="x")
        tk.Button(
            controls,
            text="New Game",
            command=self._new_game,
            bg=self.COLORS["accent"],
            fg="#102027",
            activebackground="#76e5d1",
            relief="flat",
            padx=17,
            pady=9,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
        ).pack(side="left", expand=True, fill="x", padx=(0, 5))
        tk.Button(
            controls,
            text="Restart (Reset Scores)",
            command=self._restart,
            bg=self.COLORS["panel"],
            fg=self.COLORS["text"],
            activebackground=self.COLORS["cell_hover"],
            relief="flat",
            padx=12,
            pady=9,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
        ).pack(side="left", expand=True, fill="x", padx=(5, 0))

    def _on_cell_click(self, index: int) -> None:
        if self.game.current_player != HUMAN or not self.game.play_move(index):
            return
        self._refresh_board()
        if self.game.is_over:
            self._finish_round()
            return
        self.status_label.config(text="AI is thinking...", fg=self.COLORS["muted"])
        self.root.after(250, self._play_ai_move)

    def _play_ai_move(self) -> None:
        if self.game.is_over or self.game.current_player != AI:
            return
        move = get_best_move(self.game.board)
        if move is None or not self.game.play_move(move):
            raise RuntimeError("The AI could not make a legal move in an active game.")
        self._refresh_board()
        if self.game.is_over:
            self._finish_round()

    def _refresh_board(self) -> None:
        for index, button in enumerate(self.buttons):
            mark = self.game.board[index]
            button.config(
                text=mark or "",
                fg=self.COLORS["human"] if mark == HUMAN else self.COLORS["ai"],
                state=(
                    "normal"
                    if mark is None and not self.game.is_over
                    and self.game.current_player == HUMAN
                    else "disabled"
                ),
                disabledforeground=(
                    self.COLORS["human"] if mark == HUMAN else self.COLORS["ai"]
                ),
            )
        if not self.game.is_over and self.game.current_player == HUMAN:
            self.status_label.config(text="Your turn — choose a square", fg=self.COLORS["accent"])

    def _finish_round(self) -> None:
        winner = self.game.winner
        if winner == HUMAN:
            self.scores[HUMAN] += 1
            message = "You win! Great game."
        elif winner == AI:
            self.scores[AI] += 1
            message = "AI wins. Try again!"
        else:
            self.scores["draws"] += 1
            message = "It's a draw!"
        self.status_label.config(text=message, fg=self.COLORS["accent"])
        self._update_scores()
        self._refresh_board()

    def _update_scores(self) -> None:
        for key, label in self.score_labels.items():
            label.config(text=str(self.scores[key]))

    def _new_game(self) -> None:
        self.game = TicTacToeGame()
        self._refresh_board()

    def _restart(self) -> None:
        self._new_game()
        self.scores = {HUMAN: 0, AI: 0, "draws": 0}
        self._update_scores()


def main() -> None:
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

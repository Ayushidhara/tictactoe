# Tic-Tac-Toe AI — CodSoft Artificial Intelligence Internship, Task 2

A desktop Tic-Tac-Toe game built with Python and Tkinter. You play as **X**; the computer plays as **O** using a complete Minimax search with alpha-beta pruning. The AI plays optimally, so a human cannot force a win: perfect play ends in a draw.

## Features

- Interactive 3×3 Tkinter board, with X starting.
- Unbeatable AI using recursive Minimax and alpha-beta pruning.
- Win detection for all rows, columns, and diagonals; draw detection; occupied and invalid moves are rejected.
- Turn/status messages, a score counter, **New Game** (keeps scores), and **Restart (Reset Scores)**.
- Game logic separated from the UI and tested using Python's built-in `unittest`.
- No API calls, external AI services, third-party packages, or pretrained models.

## Project structure

```text
tic-tac-toe-ai/
├── main.py                 # Application entry point
├── README.md               # Setup, algorithm, testing, and presentation guide
├── tic_tac_toe/
│   ├── __init__.py
│   ├── game.py             # Rules, game state, Minimax, alpha-beta pruning
│   └── ui.py               # Tkinter window and event handling
└── tests/
    └── test_game.py        # Game-rule and AI tests
```

## Windows and VS Code setup

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/windows/). In the installer, select **Add python.exe to PATH**. Tkinter is included with the standard Windows installer.
2. Install [Visual Studio Code](https://code.visualstudio.com/) and its Microsoft **Python** extension.
3. Open this project folder in VS Code (**File → Open Folder**).
4. Open **Terminal → New Terminal**. Confirm Python is available:

   ```powershell
   py --version
   ```

5. Run the game:

   ```powershell
   py main.py
   ```

6. To run the automated tests:

   ```powershell
   py -m unittest discover -s tests -v
   ```

There is no `requirements.txt`: the application and tests use only the Python standard library (including `tkinter`).

## How to play

Click any empty square to place X. The computer responds as O. The status text shows whose turn it is or whether the round ended in a win or draw. **New Game** starts another round and preserves all scores; **Restart (Reset Scores)** clears the board and all scores.

## Minimax algorithm

Minimax searches the possible future moves until each simulated game reaches a win or draw. For each empty square, the AI temporarily places O, recursively evaluates the opponent's replies and subsequent moves, then restores the square. The same mutable board is reused, which avoids copying at each search node.

The evaluation scores are:

| Result | Score |
|---|---:|
| AI (O) wins | `10 - depth` |
| Human (X) wins | `depth - 10` |
| Draw | `0` |

Depth is the number of moves explored from the candidate AI move. The depth adjustment makes O prefer an earlier win and, if defeat cannot be avoided, postpone it. Draws remain neutral.

### Maximizing and minimizing

- **Maximizing turn (O):** the AI considers each legal move and selects the move with the highest achievable score.
- **Minimizing turn (X):** the search assumes the human chooses the reply that produces the lowest score for O. This cautious assumption is what prevents the AI from relying on an opponent's mistake.
- The search evaluates terminal positions (win, loss, or full-board draw), then propagates the best score back up the recursive calls.

### Alpha-beta pruning

Alpha-beta pruning skips branches that cannot change the final choice. `alpha` is the best score already available to the maximizing player; `beta` is the best score already available to the minimizing player. When `beta <= alpha`, the remaining moves in that branch need not be explored. Pruning preserves Minimax's selected result while reducing work. Tic-Tac-Toe's state space is already small, but the optimization is useful to demonstrate.

## Sample gameplay demonstrations

**Opening and response**

```text
You (X): center
AI (O): chooses a corner
You (X): choose an empty square
AI (O): blocks an immediate threat or creates a winning line
Result: draw with optimal play, or AI win if X makes a mistake
```

**AI blocks a row**

```text
Board before AI move:
X | X | .
O | . | .
. | O | .
AI places O in the top-right square to stop X completing the row.
```

**Restart behavior**

```text
After a round: the result and updated score are shown.
New Game: clears only the board and starts with X.
Restart (Reset Scores): clears the board and resets all three scores.
```

## Test cases

The test suite checks:

| Scenario | Expected result |
|---|---|
| X completes a row, column, or diagonal | The winner is detected as X |
| Board is full without a winner | Game is a draw |
| A square is occupied or an index is outside 0–8 | The move is rejected |
| The AI has a winning move | Minimax selects the immediate win |
| X has an immediate winning threat | Minimax blocks it |
| Game is finished | No AI move is returned |
| All possible human move sequences are explored | AI never loses |

Run all cases with `py -m unittest discover -s tests -v`.

## GitHub upload

Create an empty repository on GitHub (do not initialize it with a README if you already have this one). Then, in the VS Code terminal opened in the project folder, run:

```powershell
git init
git add main.py tic_tac_toe tests README.md
git commit -m "Add unbeatable Minimax Tic-Tac-Toe game"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repository>.git
git push -u origin main
```

Replace the URL with the HTTPS URL for your repository. GitHub may ask you to authenticate using a browser or Git Credential Manager; do not put a password or access token in the remote URL or source files. For later updates, use `git add`, `git commit`, and `git push`.

## Demonstration video script (about 2 minutes)

1. **Introduction (0:00–0:15):** “This is my CodSoft Task 2: Tic-Tac-Toe in Python. I play as X, and the computer plays as O using Minimax. The interface uses Tkinter; no external AI or pretrained model is used.”
2. **Show the interface (0:15–0:35):** Point out the 3×3 board, turn status, scoreboard, New Game, and Restart buttons.
3. **Play a round (0:35–1:05):** Click a square and show the AI response. Make two X marks in a row when possible and explain that the AI blocks an immediate threat.
4. **Explain the algorithm (1:05–1:35):** “O maximizes the score, while the simulated X player minimizes it. The recursive search evaluates wins, losses, and draws. Alpha-beta pruning skips branches that cannot change the decision.”
5. **Show the outcome and reset (1:35–1:50):** Show the result and score. Demonstrate that New Game preserves scores and Restart resets them.
6. **Show verification (1:50–2:00):** Briefly show `py -m unittest discover -s tests -v` passing, including the test that explores human move sequences to verify the AI never loses.

## Internship viva and interview questions

**1. What is Minimax?**  
Minimax is a recursive decision algorithm for two-player, turn-based games. It chooses the move with the best worst-case outcome, assuming both players choose optimally.

**2. Why does the AI maximize and the human minimize?**  
The score is defined from O's perspective. O tries to maximize that score; X is modeled as an opponent who tries to minimize it.

**3. Why is the AI unbeatable?**  
The game is finite and small enough to search every possible continuation. The algorithm assumes the opponent chooses the strongest replies, so O cannot choose a move that permits a forced loss when another safe move exists.

**4. What do the scores +10, -10, and 0 represent?**  
They represent an AI win, a human win, and a draw. Depth adjusts win/loss scores so the AI prefers faster wins and delays unavoidable losses.

**5. What is alpha-beta pruning?**  
It is a Minimax optimization. It stops exploring a branch when its score cannot improve the maximizing player's current option or the minimizing player's current option. The optimal decision is unchanged.

**6. What is the base case of the recursion?**  
A position where someone has won or all squares are occupied. The evaluator returns the corresponding win, loss, or draw score.

**7. How do you prevent illegal moves?**  
The game model checks that an index is in range, the square is empty, and the game is still active before changing the board.

**8. How is the interface kept separate from the algorithm?**  
`game.py` contains the rules, state, and AI search. `ui.py` draws the Tkinter controls and calls the game model when a user or AI makes a move.

**9. What is the time complexity of Minimax?**  
In the general case, it is exponential in the game-tree depth, commonly written as O(b^d), where b is the average branching factor and d is the search depth. Alpha-beta pruning can substantially reduce explored nodes; its best-case complexity is O(b^(d/2)) with ideal move ordering.

**10. Why is there no requirements file?**  
The project has no third-party dependencies. Python includes the game logic, test framework, and (in the standard Windows distribution) Tkinter.

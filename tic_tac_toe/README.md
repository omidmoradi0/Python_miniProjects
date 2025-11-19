# 🧩 Tic-Tac-Toe (Python Console Game)

A simple console-based **Tic-Tac-Toe** game written in Python.  
Two players take turns marking spaces on a 3×3 grid until one wins or the game ends in a draw.

---

## 🎮 Features

- Two-player gameplay (`X` and `O`)
- Automatic turn switching
- Win and draw detection
- Simple text-based board display
- Input validation for moves

---

## 🧠 How It Works

- The game board is represented as a list of 9 elements (indexes `0`–`8`).
- Players take turns entering a number corresponding to the position on the board.
- After each move:
  - The board updates.
  - The game checks for a winner or draw.
  - The turn switches to the other player.
- The game ends when a player wins or the board is full.

---

## 🕹️ Example Gameplay

| |
---+---+---
| |
---+---+---
| |

Player O, enter your move (0-8): 4

| |
---+---+---
| O |
---+---+---
| |

Player X, enter your move (0-8): 0

yaml
Copy code

---

## 🧩 Code Structure

| Function | Description |
|-----------|-------------|
| `switch_turn(current_turn)` | Switches between players `X` and `O`. |
| `play(position, current_turn)` | Places a move on the board if the position is free. |
| `check_winner(board)` | Checks if a player has won or if the game is a draw. |
| `print_board()` | Displays the current board state in the console. |
| `is_board_full(board)` | Checks if the board is full (used for draw detection). |

---

## ⚙️ Requirements

- **Python 3.7+**

No external libraries are required.

---

## 🚀 How to Run

1. **Clone or download** the project files.
2. Open a terminal in the project folder.
3. Run the following command:

   ```bash
   python tic_tac_toe.py
Follow the on-screen instructions to play!

🏁 Game Rules
The board positions are numbered as follows:

diff
Copy code
 0 | 1 | 2
---+---+---
 3 | 4 | 5
---+---+---
 6 | 7 | 8
Players take turns choosing a position (0–8).

First player to align three of their marks in a row, column, or diagonal wins.

If the board fills without a winner, the game ends in a draw.

🧑‍💻 Author

Omid Moradi
Simple, clean, and fun Python projects for beginners!


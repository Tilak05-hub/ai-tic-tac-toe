# AI-Based Tic Tac Toe Game 🤖❌⭕


## Overview

AI-Based Tic Tac Toe Game is a Python-based game where a human player competes against an AI opponent.

The AI uses the **Minimax Algorithm** to analyze possible moves and make the optimal decision, making the AI opponent unbeatable.

This project demonstrates concepts of recursion, game theory, decision-making algorithms, and Python programming.


## Features

- Human vs AI gameplay
- Unbeatable AI opponent
- Minimax algorithm implementation
- Win and draw detection
- Input validation
- Simple command-line interface


## Technologies Used

- Python 3
- Minimax Algorithm
- Recursion
- Git & GitHub


## Project Structure

```
AI-TicTacToe/

│
├── main.py          # Main game execution file
├── board.py         # Board creation and display functions
├── game.py          # Game rules and winner checking
├── minimax.py       # AI decision-making algorithm
├── README.md        # Project documentation
└── requirements.txt # Project dependencies
```


## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Tilak05-hub/ai-tic-tac-toe.git
```

### 2. Navigate into the project folder

```bash
cd ai-tic-tac-toe
```

### 3. Run the game

```bash
python main.py
```


## How Minimax Works

The Minimax algorithm evaluates all possible future game states.

The AI assigns scores:

```
AI Win  = +1
Draw    = 0
Player Win = -1
```

The algorithm selects the move with the highest possible score, allowing the AI to always make the best decision.


## Future Improvements

- Add graphical user interface using Tkinter
- Add difficulty levels
- Add multiplayer mode
- Add sound effects
- Deploy as a web application


## Author

**Tilak S**

B.Tech Information Technology Student

GitHub:
https://github.com/Tilak05-hub
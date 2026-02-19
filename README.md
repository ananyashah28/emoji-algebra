# Emoji Algebra Puzzle Game

A mathematical puzzle game using emoji symbols to represent numbers and operations, implemented in Python 3.12 for the AWS Transform demo.

## Overview

Emoji Algebra is a terminal-based puzzle game where players solve mathematical equations using emoji symbols. Each emoji represents a number, and players must deduce the values through a series of given equations to solve the final question.

## Features

- Emoji-based mathematical puzzles with multiple difficulty levels
- Sequential equation system that builds logically
- Hint system to help stuck players
- Score tracking with time bonuses
- Three difficulty levels (Easy, Medium, Hard)
- Simple CLI menu system

## Setup Instructions

### Prerequisites
- Python 3.12 or higher
- Terminal with Unicode emoji support

### Installation

1. Navigate to the emoji-algebra directory:
   ```bash
   cd emoji-algebra
   ```

2. Create a virtual environment:
   ```bash
   uv python install 3.12
   uv venv --python 3.12 .venv312
   source .venv312/bin/activate  # On Windows: .venv312\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   uv pip install -r requirements.txt
   ```

### Running the Game

```bash
python app.py
```

## How to Play

1. **Start a New Puzzle**: Select option 1 from the main menu
2. **Analyze the Equations**: Look at the given mathematical equations
3. **Solve Step by Step**: Work through the equations to find emoji values
4. **Enter Your Answer**: Input the numerical answer for the question
5. **Use Hints if Needed**: Get hints to reveal emoji values (reduces score)

## CLI Commands

### Main Menu Options
- `1` - Start New Puzzle
- `2` - View Current Score
- `3` - Change Difficulty
- `4` - How to Play
- `5` - Quit

### Puzzle Menu Options
- `1` - Enter Answer
- `2` - Get Hint
- `3` - Show Puzzle Again
- `4` - Give Up (New Puzzle)
- `5` - Return to Main Menu

## Game Rules

1. Each emoji represents a number (1-10 for all difficulties)
2. Solve the mathematical equations to find emoji values
3. Enter your answer as a number for the final question
4. Hints are available but reduce your final score
5. Faster solving gives bonus points

## Difficulty Levels

### Easy
- 3 emojis, numbers 1-10
- Simple addition equations
- 2 given equations + 1 question

### Medium  
- 4 emojis, numbers 1-10
- Addition and subtraction
- 3 given equations + 1 question

### Hard
- 4 emojis, numbers 1-10
- Complex operations including multiplication
- 4 given equations + 1 question

## Example Gameplay

```
EMOJI ALGEBRA PUZZLE GAME
========================================
1. Start New Puzzle
2. View Current Score  
3. Change Difficulty
4. How to Play
5. Quit
----------------------------------------
Choose an option (1-5): 1

New EASY puzzle generated!

Puzzle:
------------------------------
🍎 + 🍎 = 8
🍌 + 🍎 = 9

Question: 🍌 = ?
------------------------------

Puzzle Options:
1. Enter Answer
2. Get Hint
3. Show Puzzle Again
4. Give Up (New Puzzle)
5. Return to Main Menu
Choose an option (1-5): 1
Enter your answer: 5

🎉 Correct! Well done!
Answer: 5
Time taken: 15.3 seconds
Points earned: 13
Total score: 13
```

## Scoring System

- **Base Score**: Easy=10, Medium=20, Hard=30 points
- **Hint Penalty**: -2 points per hint used
- **Time Bonus**: 
  - Under 30 seconds: +5 points
  - Under 60 seconds: +3 points  
  - Under 120 seconds: +1 point
- **Minimum Score**: 1 point (never goes below 1)

## Technical Details

- **Language**: Python 3.12
- **Dependencies**: pytest==8.0.0
- **Architecture**: Single-file application (app.py)
- **Emoji Sets**: Fruits, Animals, Objects (24 total emojis)
- **Storage**: In-memory game state (no persistent storage)

## Testing

Run the test suite:

```bash
python -m pytest tests/ -v
```

#!/usr/bin/env python3
"""
Emoji Algebra Puzzle Game
A mathematical puzzle game using emoji symbols to represent numbers and operations.
"""

import random
import time
import sys


class Puzzle:
    """Represents an emoji-based algebra puzzle."""
    
    def __init__(self):
        self.equations = []  # List of given equations
        self.question = ""   # The question to solve (e.g., "🦊 = ?")
        self.emoji_mapping = {}
        self.solution = 0
        self.difficulty = "easy"
        self.hints_used = 0


class GameSession:
    """Manages the current game session state."""
    
    def __init__(self):
        self.current_puzzle = None
        self.score = 0
        self.puzzles_solved = 0
        self.start_time = None


# Emoji sets for different categories
FRUIT_EMOJIS = ["🍎", "🍌", "🍊", "🍇", "🍓", "🥝", "🍑", "🥭"]
ANIMAL_EMOJIS = ["🐶", "🐱", "🐭", "🐹", "🐰", "🦊", "🐻", "🐼"]
OBJECT_EMOJIS = ["⚽", "🏀", "🎾", "🏈", "🎱", "🎯", "🎲", "🎮"]

# All available emojis
ALL_EMOJIS = FRUIT_EMOJIS + ANIMAL_EMOJIS + OBJECT_EMOJIS


def generate_emoji_mapping(num_emojis, difficulty):
    """Generate a mapping of emojis to numbers (1-10 for all difficulties)."""
    selected_emojis = random.sample(ALL_EMOJIS, num_emojis)
    mapping = {}
    
    # Keep all values between 1-10 to ensure results stay under 20
    numbers = random.sample(range(1, 11), num_emojis)
    
    for emoji, number in zip(selected_emojis, numbers):
        mapping[emoji] = number
    
    return mapping


def generate_system_of_equations(emoji_mapping, difficulty):
    """Generate a sequential system of equations where each line builds on the previous."""
    emojis = list(emoji_mapping.keys())
    equations = []
    
    if difficulty == "easy":
        # Easy: 2 equations, solve for the third emoji
        # Line 1: emoji_a + emoji_a = result (reveals emoji_a value)
        # Line 2: emoji_b + emoji_a = result (reveals emoji_b value, using emoji_a from line 1)
        # Question: emoji_b = ?
        
        emoji_a, emoji_b, emoji_c = emojis[0], emojis[1], emojis[2]
        
        # Line 1: Double emoji_a to reveal its value
        result1 = emoji_mapping[emoji_a] + emoji_mapping[emoji_a]
        equations.append("{} + {} = {}".format(emoji_a, emoji_a, result1))
        
        # Line 2: Use emoji_a (now known) with emoji_b to reveal emoji_b
        result2 = emoji_mapping[emoji_b] + emoji_mapping[emoji_a]
        equations.append("{} + {} = {}".format(emoji_b, emoji_a, result2))
        
        # Question: Ask for emoji_b (which appears in line 2)
        question = "{} = ?".format(emoji_b)
        solution = emoji_mapping[emoji_b]
    
    elif difficulty == "medium":
        # Medium: 3 equations, more complex chain
        # Line 1: emoji_a + emoji_a = result (reveals emoji_a)
        # Line 2: emoji_b - emoji_a = result (reveals emoji_b, using emoji_a from line 1)  
        # Line 3: emoji_c + emoji_b = result (reveals emoji_c, using emoji_b from line 2)
        # Question: emoji_c = ?
        
        emoji_a, emoji_b, emoji_c, emoji_d = emojis[0], emojis[1], emojis[2], emojis[3]
        
        # Line 1: Double emoji_a
        result1 = emoji_mapping[emoji_a] + emoji_mapping[emoji_a]
        equations.append("{} + {} = {}".format(emoji_a, emoji_a, result1))
        
        # Line 2: Use emoji_a with emoji_b (subtraction or addition)
        if emoji_mapping[emoji_b] >= emoji_mapping[emoji_a]:
            result2 = emoji_mapping[emoji_b] - emoji_mapping[emoji_a]
            equations.append("{} - {} = {}".format(emoji_b, emoji_a, result2))
        else:
            result2 = emoji_mapping[emoji_b] + emoji_mapping[emoji_a]
            equations.append("{} + {} = {}".format(emoji_b, emoji_a, result2))
        
        # Line 3: Use emoji_b (now known from line 2) with emoji_c
        result3 = emoji_mapping[emoji_c] + emoji_mapping[emoji_b]
        equations.append("{} + {} = {}".format(emoji_c, emoji_b, result3))
        
        # Question: Ask for emoji_c (which only appears in line 3)
        question = "{} = ?".format(emoji_c)
        solution = emoji_mapping[emoji_c]
    
    else:  # hard
        # Hard: 4 equations, longest chain
        # Line 1: emoji_a + emoji_a = result (reveals emoji_a)
        # Line 2: emoji_b × 2 = result (reveals emoji_b independently)
        # Line 3: emoji_c - emoji_a = result (reveals emoji_c, using emoji_a from line 1)
        # Line 4: emoji_d + emoji_c = result (reveals emoji_d, using emoji_c from line 3)
        # Question: emoji_d = ?
        
        emoji_a, emoji_b, emoji_c, emoji_d = emojis[0], emojis[1], emojis[2], emojis[3]
        
        # Line 1: Double emoji_a
        result1 = emoji_mapping[emoji_a] + emoji_mapping[emoji_a]
        equations.append("{} + {} = {}".format(emoji_a, emoji_a, result1))
        
        # Line 2: Multiply emoji_b by 2 (if small enough) or use addition
        if emoji_mapping[emoji_b] <= 5:
            result2 = emoji_mapping[emoji_b] * 2
            equations.append("{} × 2 = {}".format(emoji_b, result2))
        else:
            result2 = emoji_mapping[emoji_b] + emoji_mapping[emoji_b]
            equations.append("{} + {} = {}".format(emoji_b, emoji_b, result2))
        
        # Line 3: Use emoji_a (from line 1) with emoji_c
        if emoji_mapping[emoji_c] >= emoji_mapping[emoji_a]:
            result3 = emoji_mapping[emoji_c] - emoji_mapping[emoji_a]
            equations.append("{} - {} = {}".format(emoji_c, emoji_a, result3))
        else:
            result3 = emoji_mapping[emoji_c] + emoji_mapping[emoji_a]
            equations.append("{} + {} = {}".format(emoji_c, emoji_a, result3))
        
        # Line 4: Use emoji_c (from line 3) with emoji_d
        result4 = emoji_mapping[emoji_d] + emoji_mapping[emoji_c]
        equations.append("{} + {} = {}".format(emoji_d, emoji_c, result4))
        
        # Question: Ask for emoji_d (which only appears in line 4)
        question = "{} = ?".format(emoji_d)
        solution = emoji_mapping[emoji_d]
    
    return equations, question, solution


def create_puzzle(difficulty="easy"):
    """Create a new puzzle with the specified difficulty."""
    puzzle = Puzzle()
    puzzle.difficulty = difficulty
    
    # Determine number of emojis based on difficulty
    if difficulty == "easy":
        num_emojis = 3
    elif difficulty == "medium":
        num_emojis = 4
    else:  # hard
        num_emojis = 4  # Keep it manageable
    
    puzzle.emoji_mapping = generate_emoji_mapping(num_emojis, difficulty)
    puzzle.equations, puzzle.question, puzzle.solution = generate_system_of_equations(puzzle.emoji_mapping, difficulty)
    
    return puzzle


def display_puzzle(puzzle):
    """Display the current puzzle equations and question."""
    print("\nPuzzle:")
    print("-" * 30)
    for equation in puzzle.equations:
        print(equation)
    print()
    print("Question: {}".format(puzzle.question))
    print("-" * 30)


def get_hint(puzzle):
    """Provide a hint for the current puzzle."""
    # Extract the unknown emoji from the question
    unknown_emoji = puzzle.question.split(" = ?")[0]
    known_emojis = [emoji for emoji in puzzle.emoji_mapping.keys() if emoji != unknown_emoji]
    
    if puzzle.hints_used == 0:
        # First hint: show one known emoji value
        if known_emojis:
            emoji = random.choice(known_emojis)
            value = puzzle.emoji_mapping[emoji]
            puzzle.hints_used += 1
            return "Hint: {} = {}".format(emoji, value)
        else:
            puzzle.hints_used += 1
            return "Hint: Try working through the equations step by step"
    
    elif puzzle.hints_used == 1:
        # Second hint: show more known emoji values
        if len(known_emojis) >= 2:
            shown_count = min(2, len(known_emojis))
            shown_emojis = random.sample(known_emojis, shown_count)
            hint_text = "Hint: "
            for emoji in shown_emojis:
                hint_text += "{} = {}, ".format(emoji, puzzle.emoji_mapping[emoji])
            puzzle.hints_used += 1
            return hint_text.rstrip(", ")
        else:
            puzzle.hints_used += 1
            return "Hint: Look for equations that can help you find the unknown value"
    
    else:
        # Final hint: show all known values
        if known_emojis:
            hint_text = "Hint: "
            for emoji in known_emojis:
                hint_text += "{} = {}, ".format(emoji, puzzle.emoji_mapping[emoji])
            puzzle.hints_used += 1
            return hint_text.rstrip(", ")
        else:
            puzzle.hints_used += 1
            return "Hint: The answer is {}".format(puzzle.solution)


def validate_solution(user_answer, correct_answer):
    """Validate if the user's answer is correct."""
    try:
        user_number = int(user_answer)
        return user_number == correct_answer
    except ValueError:
        return False


def calculate_score(puzzle, time_taken):
    """Calculate score based on difficulty, hints used, and time taken."""
    base_score = {"easy": 10, "medium": 20, "hard": 30}[puzzle.difficulty]
    
    # Reduce score for hints used
    hint_penalty = puzzle.hints_used * 2
    
    # Time bonus (faster solving gets more points)
    if time_taken < 30:
        time_bonus = 5
    elif time_taken < 60:
        time_bonus = 3
    elif time_taken < 120:
        time_bonus = 1
    else:
        time_bonus = 0
    
    final_score = max(1, base_score - hint_penalty + time_bonus)
    return final_score


def display_main_menu():
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("EMOJI ALGEBRA PUZZLE GAME")
    print("=" * 40)
    print("1. Start New Puzzle")
    print("2. View Current Score")
    print("3. Change Difficulty")
    print("4. How to Play")
    print("5. Quit")
    print("-" * 40)


def display_puzzle_menu():
    """Display the puzzle-solving menu options."""
    print("\nPuzzle Options:")
    print("1. Enter Answer")
    print("2. Get Hint")
    print("3. Show Puzzle Again")
    print("4. Give Up (New Puzzle)")
    print("5. Return to Main Menu")


def display_how_to_play():
    """Display game instructions."""
    print("\n" + "=" * 50)
    print("HOW TO PLAY EMOJI ALGEBRA")
    print("=" * 50)
    print("1. Each emoji represents a number")
    print("2. Solve the mathematical equation")
    print("3. Enter your answer as a number")
    print("4. Use hints if you get stuck (reduces score)")
    print("5. Faster solving gives bonus points!")
    print()
    print("Difficulty Levels:")
    print("- Easy: Numbers 1-10, simple addition")
    print("- Medium: Numbers 1-20, addition/subtraction")
    print("- Hard: Numbers 1-50, complex operations")
    print("=" * 50)


def get_user_input(prompt):
    """Get user input with error handling."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
        sys.exit(0)


def play_puzzle(session, difficulty):
    """Main puzzle-playing loop."""
    puzzle = create_puzzle(difficulty)
    session.current_puzzle = puzzle
    puzzle_start_time = time.time()
    
    print("\nNew {} puzzle generated!".format(difficulty.upper()))
    display_puzzle(puzzle)
    
    while True:
        display_puzzle_menu()
        choice = get_user_input("Choose an option (1-5): ")
        
        if choice == "1":
            # Enter Answer
            answer = get_user_input("Enter your answer: ")
            
            if validate_solution(answer, puzzle.solution):
                puzzle_end_time = time.time()
                time_taken = puzzle_end_time - puzzle_start_time
                score = calculate_score(puzzle, time_taken)
                
                session.score += score
                session.puzzles_solved += 1
                
                print("\n🎉 Correct! Well done!")
                print("Answer: {}".format(puzzle.solution))
                print("Time taken: {:.1f} seconds".format(time_taken))
                print("Points earned: {}".format(score))
                print("Total score: {}".format(session.score))
                
                # Ask if they want another puzzle
                another = get_user_input("\nSolve another puzzle? (y/n): ").lower()
                if another.startswith('y'):
                    return play_puzzle(session, difficulty)
                else:
                    return
            else:
                print("❌ Incorrect answer. Try again!")
        
        elif choice == "2":
            # Get Hint
            hint = get_hint(puzzle)
            print("\n💡 {}".format(hint))
        
        elif choice == "3":
            # Show Puzzle Again
            display_puzzle(puzzle)
        
        elif choice == "4":
            # Give Up
            print("\nThe correct answer was: {}".format(puzzle.solution))
            print("\nAll emoji values:")
            for emoji, value in sorted(puzzle.emoji_mapping.items(), key=lambda x: x[1]):
                print("{} = {}".format(emoji, value))
            
            another = get_user_input("Try a new puzzle? (y/n): ").lower()
            if another.startswith('y'):
                return play_puzzle(session, difficulty)
            else:
                return
        
        elif choice == "5":
            # Return to Main Menu
            return
        
        else:
            print("Invalid choice. Please select 1-5.")


def main():
    """Main game loop."""
    session = GameSession()
    session.start_time = time.time()
    current_difficulty = "easy"
    
    while True:
        display_main_menu()
        choice = get_user_input("Choose an option (1-5): ")
        
        if choice == "1":
            # Start New Puzzle
            play_puzzle(session, current_difficulty)
        
        elif choice == "2":
            # View Current Score
            if session.start_time:
                total_time = time.time() - session.start_time
                print("\n" + "=" * 30)
                print("CURRENT STATISTICS")
                print("=" * 30)
                print("Total Score: {}".format(session.score))
                print("Puzzles Solved: {}".format(session.puzzles_solved))
                print("Session Time: {:.1f} minutes".format(total_time / 60))
                if session.puzzles_solved > 0:
                    avg_score = session.score / session.puzzles_solved
                    print("Average Score: {:.1f}".format(avg_score))
                print("=" * 30)
        
        elif choice == "3":
            # Change Difficulty
            print("\nSelect Difficulty:")
            print("1. Easy (Numbers 1-10)")
            print("2. Medium (Numbers 1-20)")
            print("3. Hard (Numbers 1-50)")
            
            diff_choice = get_user_input("Choose difficulty (1-3): ")
            if diff_choice == "1":
                current_difficulty = "easy"
                print("Difficulty set to EASY")
            elif diff_choice == "2":
                current_difficulty = "medium"
                print("Difficulty set to MEDIUM")
            elif diff_choice == "3":
                current_difficulty = "hard"
                print("Difficulty set to HARD")
            else:
                print("Invalid choice. Difficulty unchanged.")
        
        elif choice == "4":
            # How to Play
            display_how_to_play()
        
        elif choice == "5":
            # Quit
            print("\nThanks for playing Emoji Algebra!")
            if session.puzzles_solved > 0:
                print("Final Score: {}".format(session.score))
                print("Puzzles Solved: {}".format(session.puzzles_solved))
            print("Goodbye! 👋")
            break
        
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    print("Emoji Algebra Puzzle Game")
    print("=" * 30)
    print("Welcome to the Emoji Algebra Puzzle Game!")
    print("Solve mathematical equations using emoji symbols.")
    print()
    main()
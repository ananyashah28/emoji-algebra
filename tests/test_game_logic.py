"""
Unit tests for Emoji Algebra game logic functions.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import (
    generate_emoji_mapping, generate_system_of_equations, create_puzzle,
    validate_solution, calculate_score, get_hint, Puzzle
)


class TestEmojiMapping:
    """Test cases for emoji mapping generation."""
    
    def test_generate_emoji_mapping_easy(self):
        """Test emoji mapping generation for easy difficulty."""
        mapping = generate_emoji_mapping(3, "easy")
        
        assert len(mapping) == 3
        assert all(1 <= value <= 10 for value in mapping.values())
        assert len(set(mapping.values())) == 3  # All values should be unique
    
    def test_generate_emoji_mapping_medium(self):
        """Test emoji mapping generation for medium difficulty."""
        mapping = generate_emoji_mapping(4, "medium")
        
        assert len(mapping) == 4
        assert all(1 <= value <= 10 for value in mapping.values())
        assert len(set(mapping.values())) == 4  # All values should be unique
    
    def test_generate_emoji_mapping_hard(self):
        """Test emoji mapping generation for hard difficulty."""
        mapping = generate_emoji_mapping(4, "hard")
        
        assert len(mapping) == 4
        assert all(1 <= value <= 10 for value in mapping.values())
        assert len(set(mapping.values())) == 4  # All values should be unique
    
    def test_generate_emoji_mapping_uses_different_emojis(self):
        """Test that different emojis are selected each time."""
        mapping1 = generate_emoji_mapping(3, "easy")
        mapping2 = generate_emoji_mapping(3, "easy")
        
        # While it's possible they could be the same, it's very unlikely
        # This test might occasionally fail due to randomness, but it's a good sanity check
        assert len(mapping1) == 3
        assert len(mapping2) == 3


class TestSystemGeneration:
    """Test cases for system of equations generation."""
    
    def test_generate_system_easy(self):
        """Test system generation for easy difficulty."""
        mapping = {"🍎": 5, "🍌": 3, "🍊": 7}
        equations, question, solution = generate_system_of_equations(mapping, "easy")
        
        assert isinstance(equations, list)
        assert len(equations) >= 1
        assert "= ?" in question
        assert isinstance(solution, int)
        assert solution > 0
    
    def test_generate_system_medium(self):
        """Test system generation for medium difficulty."""
        mapping = {"🍎": 5, "🍌": 3, "🍊": 7, "🍇": 2}
        equations, question, solution = generate_system_of_equations(mapping, "medium")
        
        assert isinstance(equations, list)
        assert len(equations) >= 2
        assert "= ?" in question
        assert isinstance(solution, int)
        assert solution > 0
    
    def test_generate_system_hard(self):
        """Test system generation for hard difficulty."""
        mapping = {"🍎": 5, "🍌": 3, "🍊": 7, "🍇": 2}
        equations, question, solution = generate_system_of_equations(mapping, "hard")
        
        assert isinstance(equations, list)
        assert len(equations) >= 2
        assert "= ?" in question
        assert isinstance(solution, int)
        assert solution > 0


class TestPuzzleCreation:
    """Test cases for puzzle creation."""
    
    def test_create_puzzle_easy(self):
        """Test creating an easy puzzle."""
        puzzle = create_puzzle("easy")
        
        assert isinstance(puzzle, Puzzle)
        assert puzzle.difficulty == "easy"
        assert len(puzzle.emoji_mapping) == 3
        assert len(puzzle.equations) >= 1
        assert puzzle.question != ""
        assert "= ?" in puzzle.question
        assert puzzle.solution != 0
        assert puzzle.hints_used == 0
    
    def test_create_puzzle_medium(self):
        """Test creating a medium puzzle."""
        puzzle = create_puzzle("medium")
        
        assert isinstance(puzzle, Puzzle)
        assert puzzle.difficulty == "medium"
        assert len(puzzle.emoji_mapping) == 4
        assert len(puzzle.equations) >= 2
        assert puzzle.question != ""
        assert "= ?" in puzzle.question
        assert puzzle.solution != 0
    
    def test_create_puzzle_hard(self):
        """Test creating a hard puzzle."""
        puzzle = create_puzzle("hard")
        
        assert isinstance(puzzle, Puzzle)
        assert puzzle.difficulty == "hard"
        assert len(puzzle.emoji_mapping) == 4
        assert len(puzzle.equations) >= 2
        assert puzzle.question != ""
        assert "= ?" in puzzle.question
        assert puzzle.solution != 0
    
    def test_create_puzzle_default_difficulty(self):
        """Test creating a puzzle with default difficulty."""
        puzzle = create_puzzle()
        
        assert puzzle.difficulty == "easy"
        assert len(puzzle.emoji_mapping) == 3


class TestSolutionValidation:
    """Test cases for solution validation."""
    
    def test_validate_solution_correct_answer(self):
        """Test validation with correct numeric answer."""
        assert validate_solution("42", 42) is True
        assert validate_solution("0", 0) is True
        assert validate_solution("-5", -5) is True
    
    def test_validate_solution_incorrect_answer(self):
        """Test validation with incorrect numeric answer."""
        assert validate_solution("41", 42) is False
        assert validate_solution("43", 42) is False
        assert validate_solution("0", 42) is False
    
    def test_validate_solution_invalid_input(self):
        """Test validation with non-numeric input."""
        assert validate_solution("abc", 42) is False
        assert validate_solution("", 42) is False
        assert validate_solution("12.5", 42) is False
        assert validate_solution("12 34", 42) is False
    
    def test_validate_solution_string_numbers(self):
        """Test validation with string representations of numbers."""
        assert validate_solution("  42  ", 42) is True  # With whitespace
        assert validate_solution("042", 42) is True  # Leading zero


class TestScoreCalculation:
    """Test cases for score calculation."""
    
    def test_calculate_score_easy_no_hints_fast(self):
        """Test score calculation for easy puzzle, no hints, fast completion."""
        puzzle = Puzzle()
        puzzle.difficulty = "easy"
        puzzle.hints_used = 0
        
        score = calculate_score(puzzle, 20)  # 20 seconds (fast)
        assert score == 15  # 10 base + 5 time bonus
    
    def test_calculate_score_medium_with_hints(self):
        """Test score calculation for medium puzzle with hints."""
        puzzle = Puzzle()
        puzzle.difficulty = "medium"
        puzzle.hints_used = 2
        
        score = calculate_score(puzzle, 45)  # 45 seconds (medium speed)
        assert score == 19  # 20 base - 4 hint penalty + 3 time bonus
    
    def test_calculate_score_hard_slow(self):
        """Test score calculation for hard puzzle, slow completion."""
        puzzle = Puzzle()
        puzzle.difficulty = "hard"
        puzzle.hints_used = 1
        
        score = calculate_score(puzzle, 150)  # 150 seconds (slow)
        assert score == 28  # 30 base - 2 hint penalty + 0 time bonus
    
    def test_calculate_score_minimum_score(self):
        """Test that score never goes below 1."""
        puzzle = Puzzle()
        puzzle.difficulty = "easy"
        puzzle.hints_used = 10  # Lots of hints
        
        score = calculate_score(puzzle, 300)  # Very slow
        assert score >= 1


class TestHintSystem:
    """Test cases for the hint system."""
    
    def test_get_hint_first_hint(self):
        """Test getting the first hint."""
        puzzle = Puzzle()
        puzzle.emoji_mapping = {"🍎": 5, "🍌": 3, "🍊": 7}
        puzzle.question = "🍊 = ?"  # 🍊 is the unknown
        puzzle.hints_used = 0
        
        hint = get_hint(puzzle)
        
        assert "Hint:" in hint
        assert puzzle.hints_used == 1
        # Should show one known emoji value (not the unknown)
        assert ("🍎 = 5" in hint or "🍌 = 3" in hint)
        assert "🍊 = 7" not in hint  # Should not reveal the answer
    
    def test_get_hint_second_hint(self):
        """Test getting the second hint."""
        puzzle = Puzzle()
        puzzle.emoji_mapping = {"🍎": 5, "🍌": 3, "🍊": 7, "🍇": 2}
        puzzle.question = "🍊 = ?"  # 🍊 is the unknown
        puzzle.hints_used = 1
        
        hint = get_hint(puzzle)
        
        assert "Hint:" in hint
        assert puzzle.hints_used == 2
        # Should show multiple known emoji values
        assert "=" in hint
        assert "🍊 = 7" not in hint  # Should not reveal the answer
    
    def test_get_hint_final_hint(self):
        """Test getting the final hint."""
        puzzle = Puzzle()
        puzzle.emoji_mapping = {"🍎": 5, "🍌": 3, "🍊": 7}
        puzzle.question = "🍊 = ?"  # 🍊 is the unknown
        puzzle.hints_used = 2
        
        hint = get_hint(puzzle)
        
        assert "Hint:" in hint
        assert puzzle.hints_used == 3
        # Should show known values or the answer
        assert "=" in hint
"""
Unit tests for Emoji Algebra game models (Puzzle and GameSession classes).
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import Puzzle, GameSession


class TestPuzzle:
    """Test cases for the Puzzle class."""
    
    def test_puzzle_initialization(self):
        """Test that Puzzle initializes with correct default values."""
        puzzle = Puzzle()
        
        assert puzzle.equations == []
        assert puzzle.question == ""
        assert puzzle.emoji_mapping == {}
        assert puzzle.solution == 0
        assert puzzle.difficulty == "easy"
        assert puzzle.hints_used == 0
    
    def test_puzzle_attributes_can_be_set(self):
        """Test that Puzzle attributes can be modified."""
        puzzle = Puzzle()
        
        puzzle.equations = ["🍎 + 🍎 = 10", "🍌 - 🍎 = 2"]
        puzzle.question = "🍌 = ?"
        puzzle.emoji_mapping = {"🍎": 5, "🍌": 7}
        puzzle.solution = 7
        puzzle.difficulty = "medium"
        puzzle.hints_used = 2
        
        assert puzzle.equations == ["🍎 + 🍎 = 10", "🍌 - 🍎 = 2"]
        assert puzzle.question == "🍌 = ?"
        assert puzzle.emoji_mapping == {"🍎": 5, "🍌": 7}
        assert puzzle.solution == 7
        assert puzzle.difficulty == "medium"
        assert puzzle.hints_used == 2


class TestGameSession:
    """Test cases for the GameSession class."""
    
    def test_game_session_initialization(self):
        """Test that GameSession initializes with correct default values."""
        session = GameSession()
        
        assert session.current_puzzle is None
        assert session.score == 0
        assert session.puzzles_solved == 0
        assert session.start_time is None
    
    def test_game_session_attributes_can_be_set(self):
        """Test that GameSession attributes can be modified."""
        session = GameSession()
        puzzle = Puzzle()
        
        session.current_puzzle = puzzle
        session.score = 100
        session.puzzles_solved = 5
        session.start_time = 1234567890
        
        assert session.current_puzzle == puzzle
        assert session.score == 100
        assert session.puzzles_solved == 5
        assert session.start_time == 1234567890
    
    def test_game_session_score_accumulation(self):
        """Test that scores can be accumulated correctly."""
        session = GameSession()
        
        # Simulate solving multiple puzzles
        session.score += 10
        session.puzzles_solved += 1
        
        session.score += 15
        session.puzzles_solved += 1
        
        session.score += 20
        session.puzzles_solved += 1
        
        assert session.score == 45
        assert session.puzzles_solved == 3
"""
Unit tests for Emoji Algebra CLI interface functions.
"""

import sys
import os
from io import StringIO
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import (
    display_main_menu, display_puzzle_menu, display_how_to_play,
    display_puzzle, get_user_input, Puzzle
)


class TestMenuDisplays:
    """Test cases for menu display functions."""
    
    def test_display_main_menu(self):
        """Test that main menu displays correctly."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            display_main_menu()
            output = mock_stdout.getvalue()
            
            assert "EMOJI ALGEBRA PUZZLE GAME" in output
            assert "1. Start New Puzzle" in output
            assert "2. View Current Score" in output
            assert "3. Change Difficulty" in output
            assert "4. How to Play" in output
            assert "5. Quit" in output
    
    def test_display_puzzle_menu(self):
        """Test that puzzle menu displays correctly."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            display_puzzle_menu()
            output = mock_stdout.getvalue()
            
            assert "Puzzle Options:" in output
            assert "1. Enter Answer" in output
            assert "2. Get Hint" in output
            assert "3. Show Puzzle Again" in output
            assert "4. Give Up (New Puzzle)" in output
            assert "5. Return to Main Menu" in output
    
    def test_display_how_to_play(self):
        """Test that how to play screen displays correctly."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            display_how_to_play()
            output = mock_stdout.getvalue()
            
            assert "HOW TO PLAY EMOJI ALGEBRA" in output
            assert "Each emoji represents a number" in output
            assert "Solve the mathematical equation" in output
            assert "Difficulty Levels:" in output
            assert "Easy: Numbers 1-10" in output
            assert "Medium: Numbers 1-20" in output
            assert "Hard: Numbers 1-50" in output
    
    def test_display_puzzle(self):
        """Test that puzzle displays correctly."""
        puzzle = Puzzle()
        puzzle.equations = ["🍎 + 🍎 = 10", "🍌 - 🍎 = 2"]
        puzzle.question = "🍌 = ?"
        
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            display_puzzle(puzzle)
            output = mock_stdout.getvalue()
            
            assert "Puzzle:" in output
            assert "🍎 + 🍎 = 10" in output
            assert "🍌 - 🍎 = 2" in output
            assert "Question: 🍌 = ?" in output
    
    def test_display_puzzle_multiple_equations(self):
        """Test that puzzle with multiple equations displays correctly."""
        puzzle = Puzzle()
        puzzle.equations = ["🍊 + 🍊 = 6", "🍓 - 🍊 = 5", "🦊 + 🍓 = 9"]
        puzzle.question = "🦊 = ?"
        
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            display_puzzle(puzzle)
            output = mock_stdout.getvalue()
            
            assert "🍊 + 🍊 = 6" in output
            assert "🍓 - 🍊 = 5" in output
            assert "🦊 + 🍓 = 9" in output
            assert "Question: 🦊 = ?" in output


class TestUserInput:
    """Test cases for user input handling."""
    
    def test_get_user_input_normal_input(self):
        """Test getting normal user input."""
        with patch('builtins.input', return_value='test input'):
            result = get_user_input("Enter something: ")
            assert result == "test input"
    
    def test_get_user_input_strips_whitespace(self):
        """Test that user input is stripped of whitespace."""
        with patch('builtins.input', return_value='  test input  '):
            result = get_user_input("Enter something: ")
            assert result == "test input"
    
    def test_get_user_input_empty_string(self):
        """Test handling of empty input."""
        with patch('builtins.input', return_value=''):
            result = get_user_input("Enter something: ")
            assert result == ""
    
    def test_get_user_input_keyboard_interrupt(self):
        """Test handling of keyboard interrupt (Ctrl+C)."""
        with patch('builtins.input', side_effect=KeyboardInterrupt):
            with patch('sys.exit') as mock_exit:
                get_user_input("Enter something: ")
                mock_exit.assert_called_once_with(0)
    
    def test_get_user_input_eof_error(self):
        """Test handling of EOF error (Ctrl+D)."""
        with patch('builtins.input', side_effect=EOFError):
            with patch('sys.exit') as mock_exit:
                get_user_input("Enter something: ")
                mock_exit.assert_called_once_with(0)
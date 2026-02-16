"""
Integration tests for Emoji Algebra game session management and complete workflows.
"""

import sys
import os
from io import StringIO
from unittest.mock import patch, MagicMock
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import (
    GameSession, Puzzle, create_puzzle, play_puzzle, main,
    validate_solution, calculate_score
)


class TestGameSessionIntegration:
    """Integration tests for complete game session workflows."""
    
    def test_complete_puzzle_solving_workflow(self):
        """Test a complete puzzle solving workflow."""
        # Create a session and puzzle
        session = GameSession()
        session.start_time = time.time()
        
        puzzle = create_puzzle("easy")
        session.current_puzzle = puzzle
        
        # Verify puzzle is properly created
        assert puzzle.difficulty == "easy"
        assert len(puzzle.emoji_mapping) == 3
        assert len(puzzle.equations) >= 1
        assert puzzle.question != ""
        assert "= ?" in puzzle.question
        assert puzzle.solution != 0
        
        # Test solving the puzzle
        correct_answer = str(puzzle.solution)
        assert validate_solution(correct_answer, puzzle.solution) is True
        
        # Calculate score
        score = calculate_score(puzzle, 30)
        session.score += score
        session.puzzles_solved += 1
        
        assert session.score > 0
        assert session.puzzles_solved == 1
    
    def test_multiple_puzzle_session(self):
        """Test solving multiple puzzles in one session."""
        session = GameSession()
        session.start_time = time.time()
        
        # Solve three puzzles
        for i in range(3):
            puzzle = create_puzzle("easy")
            session.current_puzzle = puzzle
            
            # Simulate solving
            score = calculate_score(puzzle, 45)
            session.score += score
            session.puzzles_solved += 1
        
        assert session.puzzles_solved == 3
        assert session.score > 0
        
        # Test average score calculation
        avg_score = session.score / session.puzzles_solved
        assert avg_score > 0
    
    def test_hint_usage_affects_score(self):
        """Test that using hints affects the final score."""
        session = GameSession()
        
        # Create two identical puzzles
        puzzle1 = create_puzzle("medium")
        puzzle2 = create_puzzle("medium")
        puzzle2.difficulty = puzzle1.difficulty
        puzzle2.emoji_mapping = puzzle1.emoji_mapping.copy()
        puzzle2.equations = puzzle1.equations.copy()
        puzzle2.question = puzzle1.question
        puzzle2.solution = puzzle1.solution
        
        # Solve first puzzle without hints
        score1 = calculate_score(puzzle1, 60)
        
        # Solve second puzzle with hints
        puzzle2.hints_used = 2
        score2 = calculate_score(puzzle2, 60)
        
        # Score should be lower with hints
        assert score2 < score1
    
    def test_difficulty_affects_scoring(self):
        """Test that different difficulties have different base scores."""
        easy_puzzle = create_puzzle("easy")
        medium_puzzle = create_puzzle("medium")
        hard_puzzle = create_puzzle("hard")
        
        easy_score = calculate_score(easy_puzzle, 60)
        medium_score = calculate_score(medium_puzzle, 60)
        hard_score = calculate_score(hard_puzzle, 60)
        
        # Higher difficulty should give higher base scores
        assert hard_score > medium_score > easy_score


class TestGameFlowIntegration:
    """Integration tests for game flow and menu interactions."""
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_quit_game_immediately(self, mock_stdout, mock_input):
        """Test quitting the game immediately from main menu."""
        # Simulate user choosing to quit (option 5)
        mock_input.return_value = '5'
        
        # This should exit the main loop
        main()
        
        output = mock_stdout.getvalue()
        assert "Thanks for playing Emoji Algebra!" in output
        assert "Goodbye!" in output
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_view_how_to_play(self, mock_stdout, mock_input):
        """Test viewing the how to play screen."""
        # Simulate user choosing how to play (4) then quit (5)
        mock_input.side_effect = ['4', '5']
        
        main()
        
        output = mock_stdout.getvalue()
        assert "HOW TO PLAY EMOJI ALGEBRA" in output
        assert "Each emoji represents a number" in output
        assert "Difficulty Levels:" in output
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_view_initial_score(self, mock_stdout, mock_input):
        """Test viewing score at the beginning of the game."""
        # Simulate user choosing view score (2) then quit (5)
        mock_input.side_effect = ['2', '5']
        
        main()
        
        output = mock_stdout.getvalue()
        assert "CURRENT STATISTICS" in output
        assert "Total Score: 0" in output
        assert "Puzzles Solved: 0" in output
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_change_difficulty(self, mock_stdout, mock_input):
        """Test changing game difficulty."""
        # Simulate user choosing change difficulty (3), select hard (3), then quit (5)
        mock_input.side_effect = ['3', '3', '5']
        
        main()
        
        output = mock_stdout.getvalue()
        assert "Select Difficulty:" in output
        assert "Difficulty set to HARD" in output


class TestErrorHandlingIntegration:
    """Integration tests for error handling scenarios."""
    
    def test_invalid_solution_input(self):
        """Test handling of invalid solution inputs."""
        # Test various invalid inputs
        invalid_inputs = ["abc", "", "12.5", "12 34", "not a number"]
        
        for invalid_input in invalid_inputs:
            assert validate_solution(invalid_input, 42) is False
    
    def test_puzzle_creation_consistency(self):
        """Test that puzzle creation is consistent and valid."""
        for difficulty in ["easy", "medium", "hard"]:
            puzzle = create_puzzle(difficulty)
            
            # Verify puzzle structure
            assert isinstance(puzzle, Puzzle)
            assert puzzle.difficulty == difficulty
            assert len(puzzle.emoji_mapping) > 0
            assert len(puzzle.equations) >= 1
            assert puzzle.question != ""
            assert "= ?" in puzzle.question
            assert isinstance(puzzle.solution, int)
            assert puzzle.hints_used == 0
            
            # Verify emoji mapping values are in correct range (all difficulties use 1-10 now)
            assert all(1 <= v <= 10 for v in puzzle.emoji_mapping.values())
            if difficulty == "easy":
                assert len(puzzle.emoji_mapping) == 3
            elif difficulty == "medium":
                assert len(puzzle.emoji_mapping) == 4
            else:  # hard
                assert len(puzzle.emoji_mapping) == 4
    
    def test_score_calculation_edge_cases(self):
        """Test score calculation with edge cases."""
        puzzle = Puzzle()
        puzzle.difficulty = "easy"
        
        # Test with zero time (should not crash)
        puzzle.hints_used = 0
        score = calculate_score(puzzle, 0)
        assert score > 0
        
        # Test with very long time
        puzzle.hints_used = 0
        score = calculate_score(puzzle, 10000)
        assert score > 0
        
        # Test with many hints
        puzzle.hints_used = 100
        score = calculate_score(puzzle, 60)
        assert score >= 1  # Should never go below 1
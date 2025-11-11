import unittest
from unittest.mock import patch, MagicMock
import pygame
import sys
from main import PongGame, Ball, Paddle

class TestPongGame(unittest.TestCase):
    
    def setUp(self):
        # Mock pygame initialization to avoid actual window creation
        pygame.init = MagicMock()
        pygame.display.set_mode = MagicMock()
        pygame.font.SysFont = MagicMock()
        
    def test_ball_initialization(self):
        ball = Ball(400, 300, 10, (0, 255, 0))
        self.assertEqual(ball.x, 400)
        self.assertEqual(ball.y, 300)
        self.assertEqual(ball.radius, 10)
        self.assertEqual(ball.color, (0, 255, 0))
        self.assertEqual(ball.speed_x, 5)
        self.assertEqual(ball.speed_y, 5)
        
    def test_ball_movement(self):
        ball = Ball(400, 300, 10, (0, 255, 0))
        initial_x = ball.x
        initial_y = ball.y
        ball.move()
        self.assertEqual(ball.x, initial_x + ball.speed_x)
        self.assertEqual(ball.y, initial_y + ball.speed_y)
        
    def test_ball_wall_collision(self):
        ball = Ball(400, 10, 10, (0, 255, 0))  # Near top wall
        ball.speed_y = -5
        ball.move()
        # Should bounce off top wall
        self.assertGreater(ball.speed_y, 0)
        
        ball = Ball(400, 590, 10, (0, 255, 0))  # Near bottom wall
        ball.speed_y = 5
        ball.move()
        # Should bounce off bottom wall
        self.assertLess(ball.speed_y, 0)
        
    def test_paddle_initialization(self):
        paddle = Paddle(20, 250, 15, 100, (0, 0, 255))
        self.assertEqual(paddle.x, 20)
        self.assertEqual(paddle.y, 250)
        self.assertEqual(paddle.width, 15)
        self.assertEqual(paddle.height, 100)
        self.assertEqual(paddle.color, (0, 0, 255))
        self.assertEqual(paddle.speed, 7)
        
    def test_paddle_movement(self):
        paddle = Paddle(20, 250, 15, 100, (0, 0, 255))
        initial_y = paddle.y
        paddle.move_up()
        self.assertEqual(paddle.y, initial_y - paddle.speed)
        
        paddle.move_down()
        self.assertEqual(paddle.y, initial_y)
        
    def test_paddle_boundary_check(self):
        paddle = Paddle(20, 0, 15, 100, (0, 0, 255))
        paddle.move_up()  # Should not move above screen
        self.assertEqual(paddle.y, 0)
        
        paddle = Paddle(20, 500, 15, 100, (0, 0, 255))
        paddle.move_down()  # Should not move below screen
        self.assertEqual(paddle.y, 500)
        
    @patch('pygame.event.get')
    def test_game_quit_event(self, mock_event_get):
        # Mock pygame quit event
        mock_event = MagicMock()
        mock_event.type = pygame.QUIT
        mock_event_get.return_value = [mock_event]
        
        # Mock other pygame functions
        pygame.display.set_mode.return_value = MagicMock()
        pygame.font.SysFont.return_value = MagicMock()
        
        # Create game instance
        game = PongGame()
        
        # Mock sys.exit to prevent actual exit
        with patch('sys.exit') as mock_exit:
            game.run()
            mock_exit.assert_called_once()

if __name__ == '__main__':
    unittest.main()
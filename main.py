import pygame
import sys
import random

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
BALL_SIZE = 15
PADDLE_SPEED = 7
BALL_SPEED_X = 5
BALL_SPEED_Y = 5
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 120, 255)
BLACK = (0, 0, 0)

class Ball:
    def __init__(self, x, y, radius, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.speed_x = BALL_SPEED_X * random.choice((1, -1))
        self.speed_y = BALL_SPEED_Y * random.choice((1, -1))
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
    
    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius
    
    def bounce_y(self):
        self.speed_y *= -1
    
    def bounce_x(self):
        self.speed_x *= -1
    
    def reset(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.speed_x = BALL_SPEED_X * random.choice((1, -1))
        self.speed_y = BALL_SPEED_Y * random.choice((1, -1))
        self.rect.center = (self.x, self.y)

class Paddle:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.speed = PADDLE_SPEED
        self.rect = pygame.Rect(x, y, width, height)
    
    def move_up(self):
        self.y -= self.speed
        if self.y < 0:
            self.y = 0
        self.rect.y = self.y
    
    def move_down(self):
        self.y += self.speed
        if self.y + self.height > SCREEN_HEIGHT:
            self.y = SCREEN_HEIGHT - self.height
        self.rect.y = self.y
    
    def ai_follow(self, ball_y):
        if self.rect.centery < ball_y:
            self.move_down()
        elif self.rect.centery > ball_y:
            self.move_up()

class PongGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Classic Pong")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 74)
        
        # Initialize game objects
        self.ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, BALL_SIZE // 2, WHITE)
        self.player_paddle = Paddle(50, SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT, GREEN)
        self.opponent_paddle = Paddle(SCREEN_WIDTH - 50 - PADDLE_WIDTH, SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT, BLUE)
        
        # Scores
        self.player_score = 0
        self.opponent_score = 0
        
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    def update(self):
        # Player paddle movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player_paddle.move_up()
        if keys[pygame.K_s]:
            self.player_paddle.move_down()
        
        # Opponent paddle AI
        self.opponent_paddle.ai_follow(self.ball.y)
        
        # Ball movement
        self.ball.move()
        
        # Ball collision with top and bottom walls
        if self.ball.rect.top <= 0 or self.ball.rect.bottom >= SCREEN_HEIGHT:
            self.ball.bounce_y()
        
        # Ball collision with paddles
        if self.ball.rect.colliderect(self.player_paddle.rect) and self.ball.speed_x < 0:
            self.ball.bounce_x()
        if self.ball.rect.colliderect(self.opponent_paddle.rect) and self.ball.speed_x > 0:
            self.ball.bounce_x()
        
        # Scoring
        if self.ball.rect.left <= 0:
            self.opponent_score += 1
            self.ball.reset()
        if self.ball.rect.right >= SCREEN_WIDTH:
            self.player_score += 1
            self.ball.reset()
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Draw center line
        for y in range(0, SCREEN_HEIGHT, 20):
            pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH // 2 - 5, y, 10, 10))
        
        # Draw paddles and ball
        pygame.draw.rect(self.screen, self.player_paddle.color, self.player_paddle.rect)
        pygame.draw.rect(self.screen, self.opponent_paddle.color, self.opponent_paddle.rect)
        pygame.draw.ellipse(self.screen, self.ball.color, self.ball.rect)
        
        # Draw scores
        player_text = self.font.render(str(self.player_score), True, GREEN)
        opponent_text = self.font.render(str(self.opponent_score), True, BLUE)
        self.screen.blit(player_text, (SCREEN_WIDTH // 4, 20))
        self.screen.blit(opponent_text, (3 * SCREEN_WIDTH // 4, 20))
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

# Main execution
if __name__ == "__main__":
    game = PongGame()
    game.run()
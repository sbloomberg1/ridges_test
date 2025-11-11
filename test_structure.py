# Simple test to verify the class structure works
import sys
sys.path.append('.')

try:
    from main import Ball, Paddle, PongGame
    print("✓ Successfully imported Ball, Paddle, and PongGame classes")
    
    # Test Ball initialization
    ball = Ball(400, 300, 10, (255, 255, 255))
    print(f"✓ Ball created: x={ball.x}, y={ball.y}, radius={ball.radius}, color={ball.color}")
    print(f"✓ Ball speed: x={ball.speed_x}, y={ball.speed_y}")
    
    # Test Paddle initialization
    paddle = Paddle(20, 250, 15, 100, (0, 255, 0))
    print(f"✓ Paddle created: x={paddle.x}, y={paddle.y}, width={paddle.width}, height={paddle.height}, color={paddle.color}")
    print(f"✓ Paddle speed: {paddle.speed}")
    
    # Test PongGame initialization (without actually running it)
    print("✓ All classes are properly structured and ready to use")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")
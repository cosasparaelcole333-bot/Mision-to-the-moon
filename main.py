import pygame
import sys
from game import Game

# Initialize Pygame
pygame.init()

# Game settings
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Torrentino: Misión a la Luna")
    clock = pygame.time.Clock()
    
    game = Game(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
    
    running = True
    while running:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                game.handle_input(event)
            elif event.type == pygame.KEYUP:
                game.handle_input_release(event)
        
        # Update game state
        game.update()
        
        # Draw everything
        game.draw()
        pygame.display.flip()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
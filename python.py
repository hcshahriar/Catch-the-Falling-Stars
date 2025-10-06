import pygame
import random
import sys


pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🌟 Catch the Falling Stars!")


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (30, 144, 255)


clock = pygame.time.Clock()


basket_width, basket_height = 100, 20
basket = pygame.Rect(WIDTH // 2, HEIGHT - 40, basket_width, basket_height)
basket_speed = 10


star_size = 20
stars = []
for _ in range(5):
    stars.append(pygame.Rect(random.randint(0, WIDTH - star_size), random.randint(-600, 0), star_size, star_size))


score = 0
font = pygame.font.SysFont("comicsans", 36)

def draw_window():
    screen.fill(BLUE)
    pygame.draw.rect(screen, BLACK, basket)

    for star in stars:
        pygame.draw.circle(screen, YELLOW, (star.x + star_size // 2, star.y + star_size // 2), star_size // 2)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    pygame.display.update()


running = True
while running:
    clock.tick(60)

   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket.left > 0:
        basket.x -= basket_speed
    if keys[pygame.K_RIGHT] and basket.right < WIDTH:
        basket.x += basket_speed


    for star in stars:
        star.y += 5
        if star.y > HEIGHT:
            star.y = random.randint(-200, -50)
            star.x = random.randint(0, WIDTH - star_size)

       
        if basket.colliderect(star):
            score += 1
            star.y = random.randint(-200, -50)
            star.x = random.randint(0, WIDTH - star_size)

    draw_window()

pygame.quit()
sys.exit()

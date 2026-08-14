import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Bird
bird_x = WIDTH // 2
bird_y = HEIGHT // 2
bird_speed = 4
diving = False

# Fish
fish_list = []
for _ in range(10):
    fx = random.randint(50, WIDTH - 50)
    fy = random.randint(300, HEIGHT - 50)  # only in water area
    fish_list.append([fx, fy])

# Water area
water_y = 300

def draw_bird():
    color = (255, 230, 0) if not diving else (255, 120, 0)
    pygame.draw.rect(screen, color, (bird_x, bird_y, 30, 20))

def draw_fish():
    for fx, fy in fish_list:
        pygame.draw.rect(screen, (100, 200, 255), (fx, fy, 15, 10))

def draw_water():
    pygame.draw.rect(screen, (0, 100, 200), (0, water_y, WIDTH, HEIGHT - water_y))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                diving = True

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_SPACE:
                diving = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]: bird_y -= bird_speed
    if keys[pygame.K_s]: bird_y += bird_speed
    if keys[pygame.K_a]: bird_x -= bird_speed
    if keys[pygame.K_d]: bird_x += bird_speed

    # Diving catch mechanic
    if diving and bird_y + 20 > water_y:
        for f in fish_list[:]:
            fx, fy = f
            if abs(fx - bird_x) < 25 and abs(fy - bird_y) < 25:
                fish_list.remove(f)

    screen.fill((120, 200, 255))  # sky
    draw_water()
    draw_fish()
    draw_bird()

    pygame.display.flip()
    clock.tick(60)

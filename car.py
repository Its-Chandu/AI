import pygame
import random
import sys

pygame.init()

# -------------------------
# SCREEN SETTINGS
# -------------------------
WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Car Racing Game")

# -------------------------
# COLORS
# -------------------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
GRAY = (50, 50, 50)
YELLOW = (255, 255, 0)

# -------------------------
# CLOCK
# -------------------------
clock = pygame.time.Clock()

# -------------------------
# FONTS
# -------------------------
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 80)

# -------------------------
# CAR SIZE
# -------------------------
car_width = 50
car_height = 90

# -------------------------
# BUTTONS
# -------------------------
start_button = pygame.Rect(150, 350, 200, 70)
restart_button = pygame.Rect(150, 450, 200, 70)

# -------------------------
# GAME STATES
# -------------------------
game_started = False
game_over = False
winner = ""

# -------------------------
# RESET GAME
# -------------------------
def reset_game():
    global player_x, player_y
    global ai_x, ai_y
    global enemy_x, enemy_y
    global enemy_speed
    global score
    global game_over
    global winner

    # Player Car
    player_x = 120
    player_y = 550

    # AI Car
    ai_x = 320
    ai_y = 550

    # Enemy Car
    enemy_x = random.randint(70, 380)
    enemy_y = -100

    # Variables
    enemy_speed = 6
    score = 0

    game_over = False
    winner = ""

# Start with reset
reset_game()

# -------------------------
# DRAW TEXT
# -------------------------
def draw_text(text, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# -------------------------
# DRAW CENTER TEXT
# -------------------------
def draw_center_text(text, color, y):
    img = big_font.render(text, True, color)
    rect = img.get_rect(center=(WIDTH // 2, y))
    screen.blit(img, rect)

# -------------------------
# DRAW ROAD
# -------------------------
def draw_road():

    screen.fill(GRAY)

    # Road Borders
    pygame.draw.rect(screen, WHITE, (50, 0, 10, HEIGHT))
    pygame.draw.rect(screen, WHITE, (440, 0, 10, HEIGHT))

    # Middle Road Lines
    for i in range(0, HEIGHT, 40):
        pygame.draw.rect(screen, WHITE, (245, i, 10, 20))

# -------------------------
# MAIN LOOP
# -------------------------
running = True

while running:

    # Draw Road
    draw_road()

    # -------------------------
    # EVENTS
    # -------------------------
    for event in pygame.event.get():

        # Quit
        if event.type == pygame.QUIT:
            running = False

        # -------------------------
        # START BUTTON
        # -------------------------
        if not game_started:

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(event.pos):
                    game_started = True
                    reset_game()

        # -------------------------
        # RESTART BUTTON
        # -------------------------
        elif game_over:

            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_button.collidepoint(event.pos):
                    reset_game()

    # ==================================================
    # START SCREEN
    # ==================================================
    if not game_started:

        draw_center_text("AI CAR", YELLOW, 180)
        draw_center_text("RACING", YELLOW, 260)

        # Start Button
        pygame.draw.rect(
            screen,
            GREEN,
            start_button,
            border_radius=12
        )

        draw_text("START GAME", WHITE, 155, 372)

    # ==================================================
    # GAME RUNNING
    # ==================================================
    elif not game_over:

        keys = pygame.key.get_pressed()

        # -------------------------
        # PLAYER MOVEMENT
        # -------------------------
        if keys[pygame.K_LEFT] and player_x > 60:
            player_x -= 7

        if keys[pygame.K_RIGHT] and player_x < 390:
            player_x += 7

        # -------------------------
        # SMART AI MOVEMENT
        # -------------------------
        if enemy_y > 350 and abs(enemy_x - ai_x) < 90:

            # Dodge Enemy
            if enemy_x < ai_x and ai_x < 390:
                ai_x += 7

            elif enemy_x > ai_x and ai_x > 60:
                ai_x -= 7

        else:

            # Stay near center
            if ai_x < 300:
                ai_x += 2

            elif ai_x > 300:
                ai_x -= 2

        # -------------------------
        # ENEMY MOVEMENT
        # -------------------------
        enemy_y += enemy_speed

        # Respawn Enemy
        if enemy_y > HEIGHT:

            enemy_y = -100
            enemy_x = random.randint(70, 380)

            score += 1
            enemy_speed += 0.3

        # -------------------------
        # DRAW PLAYER CAR
        # -------------------------
        pygame.draw.rect(
            screen,
            BLUE,
            (player_x, player_y, car_width, car_height)
        )

        # -------------------------
        # DRAW AI CAR
        # -------------------------
        pygame.draw.rect(
            screen,
            GREEN,
            (ai_x, ai_y, car_width, car_height)
        )

        # -------------------------
        # DRAW ENEMY CAR
        # -------------------------
        pygame.draw.rect(
            screen,
            RED,
            (enemy_x, enemy_y, car_width, car_height)
        )

        # -------------------------
        # COLLISION BOXES
        # -------------------------
        player_rect = pygame.Rect(
            player_x,
            player_y,
            car_width,
            car_height
        )

        ai_rect = pygame.Rect(
            ai_x,
            ai_y,
            car_width,
            car_height
        )

        enemy_rect = pygame.Rect(
            enemy_x,
            enemy_y,
            car_width,
            car_height
        )

        # -------------------------
        # PLAYER LOSES
        # -------------------------
        if player_rect.colliderect(enemy_rect):
            game_over = True
            winner = "AI WINS!"

        # -------------------------
        # AI LOSES
        # -------------------------
        if ai_rect.colliderect(enemy_rect):
            game_over = True
            winner = "PLAYER WINS!"

        # -------------------------
        # SCORE
        # -------------------------
        draw_text("Score: " + str(score), YELLOW, 20, 20)

    # ==================================================
    # GAME OVER SCREEN
    # ==================================================
    else:

        # Dark Overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(170)
        overlay.fill(BLACK)

        screen.blit(overlay, (0, 0))

        # Winner Text
        draw_center_text(winner, YELLOW, 250)

        # Restart Button
        pygame.draw.rect(
            screen,
            BLUE,
            restart_button,
            border_radius=12
        )

        draw_text("RESTART", WHITE, 185, 472)

    # -------------------------
    # UPDATE SCREEN
    # -------------------------
    pygame.display.update()

    # FPS
    clock.tick(120)

# -------------------------
# QUIT GAME
# -------------------------
pygame.quit()
sys.exit()
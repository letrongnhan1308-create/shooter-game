import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Fighting Game")
clock = pygame.time.Clock()

# Player
player_x = 100
player_y = 300
player_width = 60
player_height = 100
player_speed = 5
player_health = 100

# Jumping
player_vel_y = 0
gravity = 0.8
jump_strength = -18
is_on_ground = True

# Weapon
current_weapon = "pistol"

# Projectiles
projectiles = []

# === ENEMY ===
enemy_x = 600
enemy_y = 300
enemy_width = 60
enemy_height = 100
enemy_speed = 3
enemy_health = 100

running = True
while running:
    clock.tick(60)
    screen.fill((30, 30, 50))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    
    # Player Movement
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player_x += player_speed
    
    # Jump
    if (keys[pygame.K_w] or keys[pygame.K_UP]) and is_on_ground:
        player_vel_y = jump_strength
        is_on_ground = False
    
    player_vel_y += gravity
    player_y += player_vel_y
    
    if player_y >= 300:
        player_y = 300
        player_vel_y = 0
        is_on_ground = True
    
    # Weapon switch
    if keys[pygame.K_1]: current_weapon = "pistol"
    if keys[pygame.K_2]: current_weapon = "shotgun"
    
    # Shoot
    if keys[pygame.K_SPACE]:
        if current_weapon == "pistol" and len(projectiles) < 6:
            projectiles.append({'x': player_x + player_width, 'y': player_y + 40, 'speed': 14})
        elif current_weapon == "shotgun" and len(projectiles) < 6:
            for i in range(3):
                projectiles.append({'x': player_x + player_width, 'y': player_y + 30 + i*12, 'speed': 13})
    
    # Update Projectiles
    for proj in projectiles[:]:
        proj['x'] += proj['speed']
        if proj['x'] > WIDTH:
            projectiles.remove(proj)
    
    # === ENEMY AI ===
    if enemy_x > player_x + 40:          # Move left toward player
        enemy_x -= enemy_speed
    elif enemy_x < player_x - 40:        # Move right
        enemy_x += enemy_speed
    
    # Enemy - Player collision (simple damage)
    if abs(player_x - enemy_x) < 50 and abs(player_y - enemy_y) < 60:
        player_health -= 0.3   # Touch damage
    
    # Check projectile hits enemy
    for proj in projectiles[:]:
        if abs(proj['x'] - enemy_x) < 40 and abs(proj['y'] - enemy_y) < 50:
            enemy_health -= 10
            projectiles.remove(proj)
            break
    
    # Draw Player
    pygame.draw.rect(screen, (0, 120, 255), (player_x, player_y, player_width, player_height))
    pygame.draw.circle(screen, (255, 220, 100), (player_x + 30, player_y + 25), 15)
    
    # Draw Enemy
    pygame.draw.rect(screen, (220, 0, 0), (enemy_x, enemy_y, enemy_width, enemy_height))
    
    # Draw Projectiles
    for proj in projectiles:
        pygame.draw.rect(screen, (255, 255, 0), (proj['x'], proj['y'], 25, 25))
    
    # Health Bars
    pygame.draw.rect(screen, (255,0,0), (player_x, player_y-25, 60, 8))
    pygame.draw.rect(screen, (0,255,0), (player_x, player_y-25, 60*(player_health/100), 8))
    
    pygame.draw.rect(screen, (255,0,0), (enemy_x, enemy_y-25, 60, 8))
    pygame.draw.rect(screen, (0,255,0), (enemy_x, enemy_y-25, 60*(enemy_health/100), 8))
    
    pygame.display.flip()

pygame.quit()
sys.exit()

import pygame
import random
import math
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Xmas Game')
clock = pygame.time.Clock()

Titlefont = pygame.font.Font("font/SuperJoyful.ttf", 100)
BiggerTitlefont = pygame.font.Font("font/SuperJoyful.ttf", 130)
font = pygame.font.Font("font/FreeSansBold.ttf", 24)

# Title Background
TitleBackground = pygame.image.load('assets/TitleBackground.png').convert_alpha()
TitleBackground = pygame.transform.scale(TitleBackground, (WINDOW_WIDTH, WINDOW_HEIGHT))
TitleBgHeight = TitleBackground.get_height()

# Snow tile for map
tile_size = 128
SnowTile = pygame.image.load('assets/snowtile.png').convert_alpha()
SnowTile = pygame.transform.scale(SnowTile, (tile_size, tile_size))

def title_background():
    global scroll_y
    scroll_y += scroll_speed

    if scroll_y >= WINDOW_HEIGHT:
        scroll_y = 0

    window.blit(TitleBackground, (0, scroll_y))
    window.blit(TitleBackground, (0, scroll_y - WINDOW_HEIGHT))

scroll_y = 0
scroll_speed = 0.5

# Play button
PlayButtonText = Titlefont.render("Play", True, (255, 255, 255))
BiggerPlayButtonText = BiggerTitlefont.render("Play", True, (255, 255, 255))
PlayButtonRect = PlayButtonText.get_rect(center=(150, 250))
BiggerPlayButtonRect = BiggerPlayButtonText.get_rect(center=PlayButtonRect.center)

def Hover():
    mousepos = pygame.mouse.get_pos()

    if PlayButtonRect.collidepoint(mousepos):
        window.blit(BiggerPlayButtonText, BiggerPlayButtonRect)
    else:
        window.blit(PlayButtonText, PlayButtonRect)
    
DialogueMessages = ["It was a calm restless Christmas Eve in the North Pole..",
                    "However there was no sound, no noise, nothing within the vicinity.",
                    "It was like as if Santa Clause was Gone..",
                    "Thats why I've called upon E.L.F to Investigate the matter",
                    "Or else, this may be the very last ever Christmas.."
                    ]
active_message = 0
DialogueMessage = DialogueMessages[active_message]
snip = font.render('', True, 'white')
Dialogue_speed = 1
Dialogue_counter = 0
Dialogue_done = False

# Player 

ElfGunnerRight = pygame.image.load('assets/ElfGunRight.png').convert_alpha()
ElfGunnerRight = pygame.transform.scale(ElfGunnerRight, (100, 100))
ElfGunnerLeft = pygame.image.load('assets/ElfGunLeft.png').convert_alpha()
ElfGunnerLeft = pygame.transform.scale(ElfGunnerLeft, (100, 100))

ElfSwordsmanRight = pygame.image.load("assets/ElfSwordRight.png").convert_alpha()
ElfSwordsmanRight = pygame.transform.scale(ElfSwordsmanRight, (100, 100))
ElfSwordsmanLeft = pygame.image.load("assets/ElfSwordLeft.png").convert_alpha()
ElfSwordsmanLeft = pygame.transform.scale(ElfSwordsmanLeft, (100, 100))

ElfGunnerRightThumbnail = pygame.transform.scale(ElfGunnerRight, (120, 120))

ElfSwordsmanLeftThumbnail = pygame.transform.scale(ElfSwordsmanLeft, (120, 120))

WoodenSword = pygame.image.load("assets/woodsword.png").convert_alpha()
WoodenSword = pygame.transform.scale(WoodenSword, (100, 100))

ElfGunnerButton = pygame.rect.Rect(0, 0, 150, 150)
ElfGunnerButton.center = (225, 300)
ElfSwordsmanButton = pygame.rect.Rect((0, 0, 150, 150))
ElfSwordsmanButton.center = (575, 300)

CurrentPlayerFrame = None

Classes = ["ElfGunner", "ElfSwordsman"]
Class = None

world_width = 2000
world_height = 2000

PLAYER_X = world_width / 2 - 100
PLAYER_Y = world_height / 2 - 100
PLAYER_VEL_X = 0
PLAYER_VEL_Y = 0

CAM_X = PLAYER_X - 350
CAM_Y = PLAYER_Y - 250

damage_cooldown = 2

player_hitbox = pygame.Rect(PLAYER_X, PLAYER_Y, 80, 80)

Player_health = 20
MAX_PLAYER_HEALTH = 20

projectiles = []
sword_angle = 0
sword_radius = 80
sword_speed = 7
sword_cooldown = 5

def choose_elf_class():
    global CurrentPlayerFrame
    ChooseClassText = font.render("Choose Your Class", True, (255, 255, 255))

    window.fill('dark gray')
    pygame.draw.rect(window, (50, 168, 82), ElfGunnerButton)
    window.blit(ElfGunnerRightThumbnail, ElfGunnerButton)

    pygame.draw.rect(window, (168, 62, 50), ElfSwordsmanButton)
    window.blit(ElfSwordsmanLeftThumbnail, ElfSwordsmanButton)

    window.blit(ChooseClassText, (300, 50))

ElfSwordsmanPicked = False
ElfGunnerPicked = False

# Enemy system
CursedSpirit1 = pygame.image.load("assets/CursedSpirit1.png").convert_alpha()
CursedSpirit2 = pygame.image.load("assets/CursedSpirit2.png").convert_alpha()
CursedSpirit3 = pygame.image.load("assets/CursedSpirit3.png").convert_alpha()
CursedSpirit4 = pygame.image.load("assets/CursedSpirit4.png").convert_alpha()
CursedSpirit5 = pygame.image.load("assets/CursedSpirit5.png").convert_alpha()

enemies = []
ENEMY_SPEED = 2
MAX_ENEMIES = 50
ENEMY_SIZE = 60
ENEMY_MAX_HP = 5
spawn_timer = 0
enemy_imgs = [
    pygame.transform.scale(CursedSpirit1, (ENEMY_SIZE, ENEMY_SIZE)),
    pygame.transform.scale(CursedSpirit2, (ENEMY_SIZE, ENEMY_SIZE)),
    pygame.transform.scale(CursedSpirit3, (ENEMY_SIZE, ENEMY_SIZE)),
    pygame.transform.scale(CursedSpirit4, (ENEMY_SIZE, ENEMY_SIZE)),
    pygame.transform.scale(CursedSpirit5, (ENEMY_SIZE, ENEMY_SIZE))
]

def spawn_enemies():
    global spawn_timer, CurrentEnemies, Wave
    spawn_timer += 1
    # Spawn system [Enemies randomly spawn near/around the player]
    if spawn_timer >= 60 and len(enemies) < MAX_ENEMIES and CurrentEnemies != MAX_ENEMIES:
        CurrentEnemies += 1
        spawn_timer = 0
        angle = random.uniform(0, 2 * math.pi)
        spawn_x = PLAYER_X + math.cos(angle) * 500
        spawn_y = PLAYER_Y + math.sin(angle) * 500
        enemies.append([spawn_x, spawn_y, random.choice(enemy_imgs), ENEMY_MAX_HP, 0, 0])

    # Draw Enemies
    for enemy in enemies:
        window_x = enemy[0] - CAM_X
        window_y = enemy[1] - CAM_Y
        window.blit(enemy[2], (window_x, window_y))
    
        bar_width = ENEMY_SIZE
        bar_height = 6
        bar_y = window_y - 10
        health_width = bar_width * (enemy[3] / ENEMY_MAX_HP)
        pygame.draw.rect(window, (150, 0, 0), (window_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(window, (0, 200, 0), (window_x, bar_y, health_width, bar_height))

    if len(enemies) == 0 and CurrentEnemies >= MAX_ENEMIES:
        Wave += 1
        Player_health = MAX_PLAYER_HEALTH
        CurrentEnemies = 0

def chase_player():
    for enemy in enemies:
        dx = PLAYER_X - enemy[0]
        dy = PLAYER_Y - enemy[1]
        distance = math.hypot(dx, dy)
        if distance != 0:
            enemy[0] += dx / distance * ENEMY_SPEED
            enemy[1] += dy / distance * ENEMY_SPEED

Mode = "Title"
Running = True
Game_over = False
Win = False
Wave = 1
CurrentEnemies = 0

while Running:
    Time = pygame.time.get_ticks()
    IdlePlayerFloat = math.sin(Time * 0.005) * 2
    MovingPlayerFloat = math.sin(Time * 0.007) * 4
    for event in pygame.event.get():
        keys = pygame.key.get_pressed()
        if event.type == pygame.QUIT:
            Running = False

        # Click detection
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousepos = pygame.mouse.get_pos()
            if Mode == "Title":
                if BiggerPlayButtonRect.collidepoint(mousepos):
                    Mode = "Dialogue"
            
            if Mode == "Choose_Class":
                if ElfSwordsmanButton.collidepoint(mousepos):
                    ElfSwordsmanPicked = True
                    CurrentPlayerFrame = ElfSwordsmanLeft
                    Class = Classes[1]
                    Mode = "GAME"
                elif ElfGunnerButton.collidepoint(mousepos):
                    ElfGunnerPicked = True
                    CurrentPlayerFrame = ElfGunnerRight
                    Class = Classes[0]
                    Mode = "GAME"
            
        # Dialogue
        if event.type == pygame.KEYDOWN:
            if Mode == "Dialogue":
                if event.key == pygame.K_RETURN and Dialogue_done:
                    active_message += 1
                    if active_message<len(DialogueMessages):
                        Dialogue_done = False
                        DialogueMessage = DialogueMessages[active_message]
                        Dialogue_counter = 0
                    else:
                        Mode = "Choose_Class"
            # Shoot snowball
            if Mode == "GAME" and Class == Classes[0]:
                if event.key == pygame.K_SPACE:
                    projectile_vel = 11 if CurrentPlayerFrame == ElfGunnerRight else -11
                    projectiles.append([PLAYER_X + 50, PLAYER_Y + 50, projectile_vel])

        # Player movement
        if keys[pygame.K_d] and Mode == "GAME":
            if ElfGunnerPicked:
                CurrentPlayerFrame = ElfGunnerRight
            else:
                CurrentPlayerFrame = ElfSwordsmanRight
            PLAYER_VEL_X = 4
        elif keys[pygame.K_a] and Mode == "GAME":
            if ElfGunnerPicked:
                CurrentPlayerFrame = ElfGunnerLeft
            else:
                CurrentPlayerFrame = ElfSwordsmanLeft
            PLAYER_VEL_X = -4
        else:
            PLAYER_VEL_X = 0

        if keys[pygame.K_w] and Mode == "GAME":
            PLAYER_VEL_Y = -4
        elif keys[pygame.K_s] and Mode == "GAME":
            PLAYER_VEL_Y = 4
        else:
            PLAYER_VEL_Y = 0

    if Mode == "Title":
        title_background() 
        Hover()

    # Dialogue
    if Mode == "Dialogue":
        window.fill('dark gray')
        pygame.draw.rect(window, 'black', [0, 400, 800, 200])

        if Dialogue_counter < Dialogue_speed * len(DialogueMessage):
            Dialogue_counter += 1
        elif Dialogue_counter >= Dialogue_speed*len(DialogueMessage):
            Dialogue_done = True
        snip = font.render(DialogueMessage[0:Dialogue_counter//Dialogue_speed], True, 'white')
        window.blit(snip, (10, 410))

    # Player & Camera Velocity
    PLAYER_X += PLAYER_VEL_X
    PLAYER_Y += PLAYER_VEL_Y

    CAM_X = PLAYER_X - 350
    CAM_Y = PLAYER_Y - 250

    start_x = -(CAM_X % tile_size)
    start_y = -(CAM_Y % tile_size)

    if Mode == "Choose_Class":
        window.fill('dark gray')
        choose_elf_class()
        
    if Mode == "GAME":
        player_hitbox.center = (PLAYER_X + 50, PLAYER_Y + 50)

        # Tiles
        for x in range(int(start_x), 800, tile_size):
            for y in range(int(start_y), 600, tile_size):
                window.blit(SnowTile, (x, y))
        # Player wave effect
        if PLAYER_VEL_X == 4 or PLAYER_VEL_X == -4 or PLAYER_VEL_Y == 4 or PLAYER_VEL_Y == -4:
            window.blit(CurrentPlayerFrame, (PLAYER_X - CAM_X, PLAYER_Y - CAM_Y + MovingPlayerFloat))
        else:    
            window.blit(CurrentPlayerFrame, (PLAYER_X - CAM_X, PLAYER_Y - CAM_Y + IdlePlayerFloat))
        
        player_bar_width = 100
        player_bar_height = 6
        player_bar_y = (PLAYER_Y - CAM_Y) - 10
        
        player_health_width = player_bar_width * (Player_health / MAX_PLAYER_HEALTH)
        pygame.draw.rect(window, (150, 0, 0), ((PLAYER_X - CAM_X), player_bar_y, player_bar_width, player_bar_height))
        pygame.draw.rect(window, (0, 200, 0), ((PLAYER_X - CAM_X), player_bar_y, player_health_width, player_bar_height))

        def player_damage():
            global Player_health
            for enemy in enemies:
                enemy_rect = pygame.Rect(enemy[0], enemy[1], ENEMY_SIZE, ENEMY_SIZE)
                if enemy_rect.colliderect(player_hitbox):
                    if (Time // 100) - enemy[5] >= damage_cooldown:
                        Player_health -= 1
                        enemy[5] = (Time//100)
        
        player_damage()

        # ELF GUNNER SNOWBALL PROJECTILES 
        if Class == Classes[0]:
            for projectile in projectiles:
                # projectile[0] = x pos
                # projectile[1] = y pos
                # projectile[2] = vel amount
                projectile[0] += projectile[2]
                screen_x = int(projectile[0] - CAM_X)
                screen_y = int(projectile[1] - CAM_Y)
                pygame.draw.circle(window, (225, 225, 225), (screen_x, screen_y), 8)

                snowball_rect = pygame.Rect([projectile[0] - 8, projectile[1] - 8, 16, 16])
                enemy_hit = False

                for enemy in enemies:
                    enemy_rect = pygame.Rect(enemy[0], enemy[1], ENEMY_SIZE, ENEMY_SIZE)
                    if enemy_rect.colliderect(snowball_rect):
                        enemy_hit = True
                        enemy[3] -= 3
                        break
                if enemy_hit or screen_x >= WINDOW_WIDTH or screen_x <= 0:
                    projectiles.remove(projectile)
        
        if Class == Classes[1]:
            # SWORDSMAN CLASS SWORD
            sword_angle = (sword_angle + sword_speed)
            rad = math.radians(sword_angle)

            PLAYER_CENTER_X = PLAYER_X + 50 - CAM_X
            PLAYER_CENTER_Y = PLAYER_Y + 50 - CAM_Y

            SWORD_X = PLAYER_CENTER_X + math.cos(rad) * sword_radius
            SWORD_Y = PLAYER_CENTER_Y + math.sin(rad) * sword_radius

            rotated_sword = pygame.transform.rotate(WoodenSword, -sword_angle - 45)
            SwordRect = rotated_sword.get_rect(center=(SWORD_X, SWORD_Y))

            window.blit(rotated_sword, SwordRect)
            
            for enemy in enemies:
                enemy_rect = pygame.Rect(enemy[0], enemy[1], ENEMY_SIZE, ENEMY_SIZE)
                sword_hitbox = rotated_sword.get_rect(center=(SWORD_X + CAM_X, SWORD_Y + CAM_Y))
                if enemy_rect.colliderect(sword_hitbox):
                    if (Time // 100) - enemy[4] >= sword_cooldown:
                        enemy[3] -= 4
                        enemy[4] = (Time // 100)

        # Enemy stuff
        spawn_enemies()
        chase_player()

        enemies = [enemy for enemy in enemies if enemy[3] > 0]

        # Player world barriers
        if PLAYER_X > world_width - 100:
            PLAYER_X = world_width - 100
        
        if PLAYER_X < 0:
            PLAYER_X = 0
        
        if PLAYER_Y < 0:
            PLAYER_Y = 0
        
        if PLAYER_Y > world_height - 100:
            PLAYER_Y = world_height - 100

        if Wave == 4:
            Win = True
        
        if Player_health <= 0:
            Game_over = True

        if Win == True:
            Mode = "End"
            WinText = font.render("You won!", True, (0, 225, 0))
            WinRect = WinText.get_rect(center=window.get_rect().center)
            window.blit(WinText, WinRect)

        
        if Game_over == True:
            Mode = "End"
            Game_overText = font.render("You died..", True, (255, 0, 0))
            Game_overrect = Game_overText.get_rect(center=window.get_rect().center)
            window.blit(Game_overText, Game_overrect)

        EnemyText = font.render(f"Current enemies {CurrentEnemies}", True, (240, 226, 177))
        WasdText = font.render(f"WASD - Move", True, (240, 226, 177))
        SpaceText = font.render(f"Space - Shoot Snowballs", True, (240, 226, 177))
        window.blit(EnemyText, (50, 100))
        window.blit(WasdText, (50, 400))
        if ElfGunnerPicked:
            window.blit(SpaceText, (50, 450))

    pygame.display.update()
    clock.tick(60)
pygame.quit()

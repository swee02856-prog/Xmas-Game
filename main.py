import pygame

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

ElfGunnerButton = pygame.rect.Rect(0, 0, 150, 150)
ElfGunnerButton.center = (225, 300)
ElfSwordsmanButton = pygame.rect.Rect((0, 0, 150, 150))
ElfSwordsmanButton.center = (575, 300)

CurrentPlayerFrame = None

PLAYER_X = 0
PLAYER_Y = 0
PLAYER_VEL_X = 0
PLAYER_VEL_Y = 0

CAM_X = PLAYER_X - 350
CAM_Y = PLAYER_Y - 250

def choose_elf_class():
    global CurrentPlayerFrame
    window.fill('dark gray')
    pygame.draw.rect(window, (255, 0, 0), ElfGunnerButton)

    pygame.draw.rect(window, (0, 0, 255), ElfSwordsmanButton)

ElfSwordsmanPicked = False
ElfGunnerPicked = False

Mode = "Title"
Running = True

while Running:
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
                    Mode = "GAME"
                elif ElfGunnerButton.collidepoint(mousepos):
                    ElfGunnerPicked = True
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

        # Player movement
        if ElfGunnerPicked:
            CurrentPlayerFrame = ElfGunnerRight
        else:
            CurrentPlayerFrame = ElfSwordsmanRight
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
        # Tiles
        for x in range(int(start_x), 800, tile_size):
            for y in range(int(start_y), 600, tile_size):
                window.blit(SnowTile, (x, y))
        
        window.blit(CurrentPlayerFrame, (PLAYER_X - CAM_X, PLAYER_Y - CAM_Y))

    pygame.display.update()
    clock.tick(60)
pygame.quit()

import pygame

pygame.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Xmas Game')
clock = pygame.time.Clock()

Titlefont = pygame.font.Font("font/SuperJoyful.ttf", 100)
BiggerTitlefont = pygame.font.Font("font/SuperJoyful.ttf", 130)

# Title Background
TitleBackground = pygame.image.load('assets/TitleBackground.png').convert_alpha()
TitleBackground = pygame.transform.scale(TitleBackground, (WINDOW_WIDTH, WINDOW_HEIGHT))
TitleBgHeight = TitleBackground.get_height()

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

    
    

Running = True
while Running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False


    title_background()
    Hover()

    pygame.display.update()
    clock.tick(60)
pygame.quit()

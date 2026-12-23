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
                    "Or else, this may be the very last ever Christmas.."]
active_message = 0
DialogueMessage = DialogueMessages[active_message]
snip = font.render('', True, 'white')
Dialogue_speed = 3
Dialogue_counter = 0
Dialogue_done = False

Mode = "Title"
Running = True

while Running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mousepos = pygame.mouse.get_pos()
            if Mode == "Title":
                if BiggerPlayButtonRect.collidepoint(mousepos):
                    Mode = "Dialogue"
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and Dialogue_done and active_message<len(DialogueMessages):
                active_message += 1
                Dialogue_done = False
                DialogueMessage = DialogueMessages[active_message]
                Dialogue_counter = 0

    if Mode == "Title":
        title_background()
        Hover()

    if Mode == "Dialogue":
        window.fill('dark gray')
        pygame.draw.rect(window, 'black', [0, 400, 800, 200])

        if Dialogue_counter < Dialogue_speed * len(DialogueMessage):
            Dialogue_counter += 1
        elif Dialogue_counter >= Dialogue_speed*len(DialogueMessage):
            Dialogue_done = True

        snip = font.render(DialogueMessage[0:Dialogue_counter//Dialogue_speed], True, 'white')
        window.blit(snip, (10, 410))
    pygame.display.update()
    clock.tick(60)
pygame.quit()

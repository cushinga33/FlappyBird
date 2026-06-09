import pygame
import random
pygame.init()

screen = pygame.display.set_mode((1000, 600))

font = pygame.font.Font(None, 50)
score = 0


clock = pygame.time.Clock()
player = pygame.image.load("Tuesday 6-7 Pygame/Player.png").convert_alpha()
player = pygame.transform.scale_by(player, .5)
playerHitbox = player.get_rect(center=(500, 300))

pipe = pygame.image.load("Tuesday 6-7 Pygame/Pipe.png").convert_alpha()
pipe = pygame.transform.scale_by(pipe, 10)
pipe2 = pygame.transform.flip(pipe, False, True)

pipeHitbox = pipe.get_rect(center=(1000, 800))
pipe2Hitbox = pipe2.get_rect(center = (1000, 0))

g = 1 
#hi 
running = True
y = 300
x = 1000
v = 1



while running:
    scoreText = font.render(f"Score: {score}", True, (0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((255, 255, 255))
    screen.blit(player, (playerHitbox))
    screen.blit(pipe, (pipeHitbox))
    screen.blit(pipe2, (pipe2Hitbox))
    screen.blit(scoreText, (0,0))

    g = g + .5

    playerHitbox.y += g

    pipeHitbox.x -= 10
    pipe2Hitbox.x -= 10

    if playerHitbox.y > 500:
        playerHitbox.y = 500

    if pipeHitbox.x < -500:
        pipeHitbox.x = 1000
        pipe2Hitbox.x = 1000
        score += 1
        pipeY = random.randint(-500, -100)
        pipe2Hitbox.y = pipeY
        pipeHitbox.y = pipeY + 800


    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        g = -8        

    if playerHitbox.colliderect(pipeHitbox) or playerHitbox.colliderect(pipe2Hitbox):
        running = False 

    pygame.display.flip()
    clock.tick(60)
 
pygame.quit()




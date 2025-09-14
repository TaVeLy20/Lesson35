import pygame
import random
pygame.init()

sprcolchanevnt = pygame.USEREVENT + 1
bgdcolchanevnt = pygame.USEREVENT + 2

blue = pygame.Color("blue")
lightblue = pygame.Color("lightblue")
darkblue = pygame.Color("darkblue")

yellow = pygame.Color("yellow")
magenta = pygame.Color("magenta")
orange = pygame.Color("orange")
white = pygame.Color("white")


class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

    def update(self):
        self.rect.move_ip(self.velocity)
        
        boundaryhit = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundaryhit = True
        
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundaryhit = True
        
        if boundaryhit:
            pygame.event.post(pygame.event.Event(sprcolchanevnt))
            pygame.event.post(pygame.event.Event(bgdcolchanevnt))

    def changecolor(self):
        self.image.fill(random.choice([yellow, magenta, orange, white]))

def changebgcolor():
    global bgcolor
    bgcolor = random.choice([blue, lightblue, darkblue])

allspriteslist = pygame.sprite.Group()

sp1 = Sprite(white, 20, 30)

sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)

allspriteslist.add(sp1)

screen = pygame.display.set_mode((500, 400))

pygame.display.set_caption("Colorful Bounce!!!")

bgcolor = blue

screen.fill(bgcolor)

exit = False

clock = pygame.time.Clock()

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        
        elif event.type == sprcolchanevnt:
            sp1.changecolor()
        
        elif event.type == bgdcolchanevnt:
            changebgcolor()

    allspriteslist.update()

    screen.fill(bgcolor)

    allspriteslist.draw(screen)

    pygame.display.flip()

    clock.tick(240)

pygame.quit()
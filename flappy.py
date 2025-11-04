import pyautogui,pygame,random,time
pygame.init()
WIDTH,HEIGHT=864,900
screen=pygame.display.set_mode((WIDTH,HEIGHT))
bg=pygame.transform.scale(pygame.image.load("bird bg.png"),(WIDTH,HEIGHT))
grnd=pygame.image.load("bird ground.png")
pipe=pygame.image.load("a birds pipes.png")
brd1=pygame.image.load("ima bird.png")
brd2=pygame.image.load("brd2.png")
brd3=pygame.image.load("brd3.png")

run=True


class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.images=[brd1,brd2,brd3]
        self.index=0
        self.image=self.images[0]
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y
flap=Bird(WIDTH//4,HEIGHT//2)
sgroup=pygame.sprite.Group()
sgroup.add(flap)
while run==True:
    screen.blit(bg,(0,0))
    screen.blit(grnd,(0,850))
    sgroup.draw(screen)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    pygame.display.update()
import pygame, random, sys
from pygame.locals import *

# ================= CONFIG =================
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 800
SPEED = 10
GRAVITY = 1
GAME_SPEED = 10

GROUND_WIDTH = 2 * SCREEN_WIDTH
GROUND_HEIGHT = 100

PIPE_WIDTH = 80
PIPE_HEIGHT = 500
PIPE_GAP = 230

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

BACKGROUND = pygame.image.load('background-day.png')
BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))

font = pygame.font.SysFont(None, 40)

# ================= SAVE =================
def carregar_dados():
    try:
        with open("save.txt", "r") as f:
            data = f.read().split(",")
            return int(data[0]), data[1:]
    except:
        return 0, ["PICANHA"]

def salvar_dados(picanha, skins):
    with open("save.txt", "w") as f:
        f.write(str(picanha) + "," + ",".join(skins))

def carregar_recorde():
    try:
        with open("recorde.txt", "r") as f:
            return int(f.read())
    except:
        return 0

def salvar_recorde(valor):
    with open("recorde.txt", "w") as f:
        f.write(str(valor))

picanha_total, skins_compradas = carregar_dados()
maior_recorde = carregar_recorde()

# ================= MENU =================
def main_menu(screen, selected_skin):
    font_big = pygame.font.SysFont(None, 70)
    font = pygame.font.SysFont(None, 40)

    options = ["JOGAR", "SKINS"]
    selected = 0
    y_offset = 0
    direction = 1

    while True:
        screen.blit(BACKGROUND, (0, 0))

        bird_img = pygame.image.load(f'assets/birds/{selected_skin}/mid.png').convert_alpha()
        rect = bird_img.get_rect(center=(200, 250))

        title = font_big.render("GABRIEL'S BIRD", True, (255,255,0))
        screen.blit(title, (0,0))

        y_offset += direction * 0.03
        if abs(y_offset) > 8:
            direction *= -1

        screen.blit(bird_img, (rect.x, rect.y + y_offset))

        for i, opt in enumerate(options):
            color = (255,215,0) if i == selected else (255,255,255)
            screen.blit(font.render(opt, True, color), (160,600+i*60))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == QUIT:
                pygame.quit()
                sys.exit()
            if e.type == KEYDOWN:
                if e.key == K_UP:
                    selected = (selected-1)%len(options)
                if e.key == K_DOWN:
                    selected = (selected+1)%len(options)
                if e.key == K_RETURN:
                    return options[selected]

# ================= LOJA =================
def skin_menu(screen, picanha_total, skins_compradas):
    font = pygame.font.SysFont(None, 40)

    skins = [("PICANHA",0),("OMNIMAN",10),("OMNIMAN2",20),("67",67)]
    index = 0

    while True:
        screen.blit(BACKGROUND, (0,0))

        name, price = skins[index]

        screen.blit(font.render(name, True,(255,255,255)), (140,200))
        screen.blit(font.render(f"Preço: {price}", True,(255,255,0)), (120,260))
        screen.blit(font.render(f"Picanha: {picanha_total}", True,(255,0,0)), (100,50))

        if name in skins_compradas:
            msg = "ENTER = EQUIPAR"
        else:
            msg = "ENTER = COMPRAR"

        screen.blit(font.render(msg, True,(255,255,255)), (70,600))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == QUIT:
                pygame.quit()
                sys.exit()

            if e.type == KEYDOWN:
                if e.key == K_RIGHT:
                    index = (index+1)%len(skins)
                if e.key == K_LEFT:
                    index = (index-1)%len(skins)

                if e.key == K_RETURN:
                    name, price = skins[index]

                    if name in skins_compradas:
                        return name, picanha_total, skins_compradas

                    elif picanha_total >= price:
                        picanha_total -= price
                        skins_compradas.append(name)
                        salvar_dados(picanha_total, skins_compradas)

                if e.key == K_ESCAPE:
                    return None, picanha_total, skins_compradas

# ================= GAME OVER =================
gameover_img = pygame.image.load('assets/ui/gameover.png').convert_alpha()
gameover_img = pygame.transform.scale(gameover_img, (400, 900))

def game_over_screen(screen):
    font_big = pygame.font.SysFont(None, 70)
    font = pygame.font.SysFont(None, 40)

    options = ["RESTART", "MENU"]
    selected = 0

    while True:
        screen.blit(BACKGROUND, (0,0))  # fundo bonito

        screen.blit(gameover_img, (0, 0))  # posição da imagem
        (100, 50)   # mais alto
        (0, 0)      # tela inteira
        (80, 150)   # centralizado

        screen.blit(font_big.render("MUITO FRACO", True,(0,0,0)), (30,300))

        for i,opt in enumerate(options):
            color = (255,215,0) if i==selected else (255,255,255)
            screen.blit(font.render(opt,True,color),(130,600+i*60))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == QUIT:
                pygame.quit()
                sys.exit()
            if e.type == KEYDOWN:
                if e.key == K_UP:
                    selected = (selected-1)%2
                if e.key == K_DOWN:
                    selected = (selected+1)%2
                if e.key == K_RETURN:
                    return options[selected]

# ================= CLASSES =================
class Bird(pygame.sprite.Sprite):
    def __init__(self, skin):
        super().__init__()
        self.images = [
            pygame.image.load(f'assets/birds/{skin}/up.png').convert_alpha(),
            pygame.image.load(f'assets/birds/{skin}/mid.png').convert_alpha(),
            pygame.image.load(f'assets/birds/{skin}/down.png').convert_alpha()
        ]
        self.speed = 0
        self.image = self.images[1]
        self.rect = self.image.get_rect(center=(200,400))
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.speed += GRAVITY
        self.rect.y += self.speed

        if self.speed < 0:
            self.image = self.images[0]
        else:
            self.image = self.images[2]

        self.mask = pygame.mask.from_surface(self.image)

    def bump(self):
        self.speed = -SPEED

class Pipe(pygame.sprite.Sprite):
    def __init__(self, inv, x, size):
        super().__init__()
        self.image = pygame.transform.scale(
            pygame.image.load('pipe-red.png').convert_alpha(),
            (PIPE_WIDTH, PIPE_HEIGHT)
        )
        self.rect = self.image.get_rect(x=x)
        self.passed = False

        if inv:
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.y = -(self.rect.height-size)
        else:
            self.rect.y = SCREEN_HEIGHT-size

        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= GAME_SPEED

class Coin(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.transform.scale(
            pygame.image.load('coin.png').convert_alpha(),(30,30)
        )
        self.rect = self.image.get_rect(center=(x,y))
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= GAME_SPEED

class Ground(pygame.sprite.Sprite):
    def __init__(self,x):
        super().__init__()
        self.image = pygame.transform.scale(
            pygame.image.load('base.png').convert_alpha(),
            (GROUND_WIDTH,GROUND_HEIGHT)
        )
        self.rect = self.image.get_rect(x=x,y=SCREEN_HEIGHT-GROUND_HEIGHT)
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= GAME_SPEED

# ================= HELPERS =================
def is_off(s):
    return s.rect.right < 0

def spawn(x):
    size = random.randint(100,300)
    p1 = Pipe(False,x,size)
    p2 = Pipe(True,x,SCREEN_HEIGHT-size-PIPE_GAP)
    coin = Coin(x+PIPE_WIDTH//2, SCREEN_HEIGHT-size-PIPE_GAP//2)
    return p1,p2,coin

# ================= LOOP =================
selected_skin = "PICANHA"
skip_menu = False

while True:

    if not skip_menu:
        while True:
            choice = main_menu(screen, selected_skin)
            if choice == "SKINS":
                result = skin_menu(screen, picanha_total, skins_compradas)
                if result[0]:
                    selected_skin = result[0]
                picanha_total, skins_compradas = result[1], result[2]
            elif choice == "JOGAR":
                break

    bird = Bird(selected_skin)
    bird_group = pygame.sprite.Group(bird)

    ground_group = pygame.sprite.Group(Ground(0), Ground(GROUND_WIDTH))
    pipe_group = pygame.sprite.Group()
    coin_group = pygame.sprite.Group()

    for i in range(2):
        p1,p2,c = spawn(SCREEN_WIDTH*i+800)
        pipe_group.add(p1,p2)
        coin_group.add(c)

    score = 0
    picanha = 0

    clock = pygame.time.Clock()

    while True:
        clock.tick(30)

        for e in pygame.event.get():
            if e.type == QUIT:
                pygame.quit(); sys.exit()
            if e.type == KEYDOWN and e.key == K_SPACE:
                bird.bump()

        screen.blit(BACKGROUND,(0,0))

        if is_off(ground_group.sprites()[0]):
            ground_group.remove(ground_group.sprites()[0])
            ground_group.add(Ground(GROUND_WIDTH-20))

        if is_off(pipe_group.sprites()[0]):
            pipe_group.remove(pipe_group.sprites()[0])
            pipe_group.remove(pipe_group.sprites()[0])
            p1,p2,c = spawn(SCREEN_WIDTH*2)
            pipe_group.add(p1,p2)
            coin_group.add(c)

        bird_group.update()
        ground_group.update()
        pipe_group.update()
        coin_group.update()

        for pipe in pipe_group:
            if not pipe.passed and pipe.rect.right < bird.rect.left:
                pipe.passed = True
                score += 0.5

        hits = pygame.sprite.spritecollide(bird, coin_group, True, pygame.sprite.collide_mask)
        if hits:
            picanha += len(hits)

        bird_group.draw(screen)
        pipe_group.draw(screen)
        coin_group.draw(screen)
        ground_group.draw(screen)

        screen.blit(font.render(f"Score: {int(score)}",True,(255,255,0)),(10,10))
        screen.blit(font.render(f"Recorde: {maior_recorde}",True,(0,255,0)),(10,40))
        screen.blit(font.render(f"Picanha: {picanha}",True,(255,0,0)),(10,70))

        pygame.display.update()

        if (pygame.sprite.groupcollide(bird_group, ground_group, False, False, pygame.sprite.collide_mask) or
            pygame.sprite.groupcollide(bird_group, pipe_group, False, False, pygame.sprite.collide_mask)):

            picanha_total += picanha
            salvar_dados(picanha_total, skins_compradas)

            if int(score) > maior_recorde:
                salvar_recorde(int(score))
                maior_recorde = int(score)

            choice = game_over_screen(screen)

            if choice == "RESTART":
                skip_menu = True
                break
            else:
                skip_menu = False
                break
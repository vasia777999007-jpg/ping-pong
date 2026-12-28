from pygame import*
window = display.set_mode((700, 500))
display.set_caption('пинг-понг')
FPS = 60
clock = time.Clock()

game = True
finish = False

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_speed, player_x, player_y, player_rect_x, player_rect_y):
        super().__init__()
        self.player_rect_x = player_rect_x
        self.player_rect_y = player_rect_y
        self.image = transform.scale(image.load(player_image), (self.player_rect_x, self.player_rect_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update1(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 495:
            self.rect.y += self.speed
    def update2(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 495:
            self.rect.y += self.speed

player1 = Player('p8.png', 5, 0, 250, 10, 100)
player2 = Player('p8.png', 5, 690, 250, 10, 100)


while game:
    for i in event.get():
        if i.type == QUIT:
            game = False
    
    if not finish:
        window.fill((41, 229, 195))
        player1.update1()
        player2.update2()
        player1.reset()
        player2.reset()
        display.update()
    clock.tick(FPS)

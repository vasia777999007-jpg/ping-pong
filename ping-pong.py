from pygame import*
font.init()
win_height = 500
win_weight = 700
window = display.set_mode((win_weight, win_height))
display.set_caption('пинг-понг')
FPS = 60
clock = time.Clock()

game = True
finish = False

font1 = font.Font(None, 35)
lose1 = font1.render('Player1 Lose!', True, (180, 0, 0))
lose2 = font1.render('Player2 Lose!', True, (180, 0, 0))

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

speed_x = 3
speed_y = 3

player1 = Player('p8.png', 5, 0, 250, 10, 100)
player2 = Player('p8.png', 5, 690, 250, 10, 100)
Ball = GameSprite('мяч (1).png', speed_x, 350, 250, 25, 25)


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
        Ball.reset()
        Ball.rect.x += speed_x
        Ball.rect.y += speed_y
        if Ball.rect.y > win_height-50 or Ball.rect.y < 0:
            speed_y *= -1
        if sprite.collide_rect(player1, Ball) or sprite.collide_rect(player2, Ball):
            speed_x *= -1
        if Ball.rect.x < 0:
            finish = True
            window.blit(lose1, (250, 200))
        if Ball.rect.x > 700:
            finish = True
            window.blit(lose2, (250, 200))


        display.update()

    clock.tick(FPS)

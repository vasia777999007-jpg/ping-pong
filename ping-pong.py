from pygame import*
window = display.set_mode((700, 500))
display.set_caption('пинг-понг')
FPS = 60
clock = time.Clock()

game = True

while game:
    for i in event.get():
        if i.type == QUIT:
            game = False
    window.fill((41, 229, 195))
    clock.tick(FPS)
    display.update()

from pico2d import *

open_canvas()
character = load_image('animation_sheet.png')
background = load_image('TUK_GROUND.png')

running = True

while running:
    clear_canvas()
    background.draw(400, 300)
    update_canvas()

close_canvas()
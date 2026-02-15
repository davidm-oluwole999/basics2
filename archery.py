import pgzrun
import random, pyautogui

WIDTH, HEIGHT= pyautogui.size()
game_stage='start'

bow= Actor("bow.png")
bow.angle= -57
bow.dead= False
bow.countdown= 90
bow.pos= (WIDTH//2, HEIGHT- 60)
speed= 5
target= []
arrows= []
score= 0
direction= 1

def create_target():
    if game_stage == 'play':
        op= Actor("target.png")
        target.append(op)
        target[-1].x = random.randint(0, WIDTH-50)
        target[-1].y = 10
        print('hello')

def draw():
    screen.clear()
    screen.fill("royal blue")
    if game_stage == 'start':
        screen.draw.text('Press Space to Start the Game\n Press Space to Shoot the Target\n If the target hits you , you willl lose!\n Good Luck!',(WIDTH//3, HEIGHT//3))
    elif game_stage == 'play':
        bow.draw()
        screen.draw.text("Score = "+ str(score), (50,50))
        for t in target:
            t.draw()
        for a in arrows:
            a.draw()
    elif game_stage == 'over': 
        screen.clear() 
        game_over()
    # print(bow.dead)
            

def game_over():
    screen.draw.text("Game Over", (WIDTH/ 2, HEIGHT/ 2) )

def update():
    global score, direction, arrows, game_stage
    if game_stage == 'play':
        if keyboard.left:
            bow.x -= speed
            if bow.x <= 40:
                bow.x= 40
        elif keyboard.right:
            bow.x += speed
            if bow.x >= WIDTH- 40:
                bow.x= WIDTH - 40
        for a in arrows:
            if a.y <= 0:
                arrows.remove(a)
            else:
                a.y-= 10
        '''if len(target)> 0 and (target[-1].x > WIDTH- 80 or target[0].x < 80):
            direction= direction *-1'''
        for t in target:
            t.y += 2
            # t.x += 5* direction
            if t.y >= HEIGHT:
                target.remove(t)
                '''e.y= -100
                e.x = random.randint(40, WIDTH- 40)'''
            for a in arrows:
                if t.colliderect(a):
                    '''sounds.eep.play()'''
                    score+= 100 
                    arrows.remove(a)
                    target.remove(t)
                    # if len(target)== 0:
                    #     game_over()
            if t.colliderect(bow):
                bow.dead= True
        if bow.dead:
            bow.countdown-= 1
            game_stage= 'over'
        '''if ship.countdown== 0:
            ship.dead= False
            ship.countdown= 90'''
 
def on_key_down(key):
    global arrows, game_stage
    if game_stage == 'start':
        if key == keys.SPACE:
            game_stage= 'play'
    if bow.dead == False: # !ship.dead
        if key == keys.SPACE:
            spear= Actor("spear.png")
            spear.angle= 45
            arrows.append(spear)
            arrows[-1].x= bow.x
            arrows[-1].y= bow.y- 50
clock.schedule_interval(create_target, 1)
pgzrun.go()      
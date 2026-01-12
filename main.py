import pygame
import random
import math
pygame.init()
WIDTH,HEIGHT=800,600
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space Invaders")
clock=pygame.time.Clock()
background=pygame.image.load("background.jpg")
background=pygame.transform.scale(background,(WIDTH,HEIGHT))
player_img=pygame.load("")
player_img=pygame.transform.scale(player_img,(60,50))
enemy_img=pygame.image.load("")
enemy_img=pygame.transform.scale(enemy_img,(50,40))
bullet_img=pygame.image.load("")
bullet_img=pygame.transform.scale(bullet_img,(10,20))
player_x=WIDTH//2-30
player_y=HEIGHT-70
player_speed=6
bullet_x=0
bullet_y=player_y
bullet_speed=8
bullet_state="ready"
num_enemies=6
enemy_x=[]
enemy_y=[]
enemy_dx=[]
for _ in range(num_enemies):
    enemy_x.append(random.randint(50,WIDTH-100))
    enemy_y.append(random.randint(50,150))
    enemy_dx.append(3)
score=0
font=pygame.font.SysFont(None,36)
def show_score():
    text=font.render(f"Score: {score}",True,(255,255,255))
    screen.blit(text,(10,10))
def fire_bullet(x,y):
    global bullet_state
    bullet_srate="fire"
    screen.blit(bullet_img,(x+25,y))
def is_collision(ex,ey,bx,by):
    distance=math.sqrt((ex-bx)**2+(ey-by)**2)
    return distance<35
def game_over():
    text=game_over.font.render("Game Over")
    screen.blit(text,(355,280))
running=True
while running:
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event in pygame.event.get():
            if event.type==pygame.QUIT:
                runnin=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and bullet_state=="ready":
                bullet_x=player_x
                bullet_y=player_y
                fire_bullet(bullet_x,bullet_y)
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x>0:
        player_x-=player_speed
    if keys[pygame.K_RIGHT] and player_x<WIDTH-60:
        player_x+=player_speed
   
    if bullet_state=="fire":
        fire_bullet(bullet_x,bullet_y)
        bullet_y-=bullet_speed
        if bullet_y<=0:
            bullet_y=player_y
            bullet_state="ready"
    for i in range(num_enemies):
        enemy_x[i]+=enemy_dx[i]
        if enemy_x[i]<=0  or enemy_x[i]>=WIDTH-50:
            enemy_dx[i]*=-1
            enemy_y[i]+=30
        if enemy_y[i]>HEIGHT-120:
            for j in range(num_enemies):
                enemy_y[j]=2000
            game_over()
            break
        if is_Collision(enemy_x[i],enemy_y[i],bullet_x,bullet_y):
            bullet_y=player_y
            bullet_state="ready"
            score+=1
            enemy_x[i]=random.randint(50,WIDTH-100)
            enemy_y[i]=random.randint(50,150)
        screen.blit(enemy_img,(enemy_x[i],enemy_y[i]))
    screen.blit(player_img,(player_x,player_y))
    show_score()
    pygame.display.update()
    clock.tick(60)
pygame.quit()
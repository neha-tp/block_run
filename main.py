import pygame
import sys

pygame.init()

width, height=800,400
screen=pygame.display.set_mode((width, height))
pygame.display.set_caption("Block Run 🎉")

white=(255,255,255)
black=(0,0,0)
ground_color=(50,50,50)
block_color=(255, 127, 80)

def run_game():
    import random

    clock=pygame.time.Clock()
    font=pygame.font.SysFont(None, 36)

    score=0
    start_ticks=pygame.time.get_ticks()

    block_width, block_height=50,50
    block_x=100
    block_y=height-block_height-40
    block_rect=pygame.Rect(block_x, block_y, block_width, block_height)
    block_vel_y=0
    gravity=1
    is_jumping=False

    ground_y=height-40

    obstacle_width, obstacle_height=30, 60
    obstacle_speed=5
    obstacle_list=[]

    def spawn_obstacle():
        gap=random.randint(300,600)
        last_obstacle_x=obstacle_list[-1].x if obstacle_list else width
        obstacle_x=last_obstacle_x+gap
        obstacle_y=ground_y-obstacle_height
        return pygame.Rect(obstacle_x, obstacle_y, obstacle_width, obstacle_height)
    
    for i in range(3):
        obstacle_list.append(spawn_obstacle())

    running=True
    game_over=False

    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE and not is_jumping:
                    block_vel_y=-20
                    is_jumping=True

                if game_over:
                    running=False

        if not game_over:
            block_vel_y+=gravity
            block_rect.y+=block_vel_y

            if(block_rect.bottom>=ground_y):
                block_rect.bottom=ground_y
                block_vel_y=0
                is_jumping=False

            for obstacle in obstacle_list:
                obstacle.x-=obstacle_speed

                if block_rect.colliderect(obstacle):
                    game_over=True
            
            obstacle_list=[i for i in obstacle_list if i.right>0]

            if len(obstacle_list)<5:
                if obstacle_list[-1].x<width-random.randint(250, 400):
                    obstacle_list.append(spawn_obstacle())

            score=(pygame.time.get_ticks()-start_ticks)//100

            if score%50==0 and score!=0:
                obstacle_speed+=0.01

        screen.fill((173, 216, 230))

        pygame.draw.rect(screen, ground_color, (0, ground_y, width, 40))

        pygame.draw.rect(screen, block_color, block_rect)

        for obstacle in obstacle_list:
            pygame.draw.rect(screen, (128, 0, 0), obstacle)

        score_text=font.render(f"Score: {score}", True, black)
        screen.blit(score_text, (10, 10))

        if game_over:
            over_text=font.render("GAME OVER!", True, black)
            screen.blit(over_text, (width//2-over_text.get_width()//2, height//2))

        pygame.display.update()
        clock.tick(60)

while True:
    run_game()
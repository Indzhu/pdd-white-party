import pygame
import sys
import random

pygame.init()
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Убеги от YETI")
    
back = pygame.transform.scale(pygame.image.load('шедлетский.png'),(width,height))

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image , width,height,x,y,speed_x , speed_y):
        super().__init__()
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load(sprite_image),(self.width,self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed_x = speed_x
        self.speed_y = speed_y
    
    def draw_image(self):
        screen.blit(self.image,(self.rect.x,self.rect.y))

class Player(GameSprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x, speed_y,hp):
        super().__init__(sprite_image , width, height, x, y, speed_x, speed_y)
        self.hp = hp

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 5:
            self.rect.x -= self.speed_x
        if keys[pygame.K_d] and self.rect.x < width - 80:
            self.rect.x += self.speed_x


    def fire(self):
        bullet = Bullet("bullet.png", 15, 20, self.rect.centerx, self.rect.top, 0, 10)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed_y
        if self.rect.y > 600:
            self.rect.y = -40
            self.rect.x = random.randint(0, 800)

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed_y
        self.rect.x += self.speed_x
        if self.rect.y > 600 or self.rect.x < 0 or self.rect.x > 800:
            self.rect.y = random.randint(-150, -50)
            self.rect.x = random.randint(0, 800)

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed_y
        if self.rect.y < 0:
            self.kill()

score = 0            

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('rampage-song.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.5)
fire_sound = pygame.mixer.Sound('fire.ogg')
boom_sound = pygame.mixer.Sound('boom.ogg') 

lemon = (255, 250, 205)
font_win = pygame.font.SysFont('Georgia',32)
text_win = font_win.render('GAMEOVER', True, (0, 0, 0))
font_hp = pygame.font.SysFont('Ultra',32)
font_enemy = pygame.font.SysFont('Arial', 32)
hurry = Player("WOMAN.png", 100, 100, 550, 550, 5, 0, 3)

font_hp_render = font_hp.render(f'HP:{hurry.hp} ', True , lemon)
font_enemy_render = font_enemy.render(f'Killed enemies: {score}', True,lemon)

enemies = pygame.sprite.Group()
for i in range(5):
    other_sprite = Enemy("1x1x1x1.png", 100, 100, random.randint(0, 800), 0 , 5, 1)
    enemies.add(other_sprite)

bullets = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
for i in range(3):
    asteroid = Asteroid("asteroid.png", 80, 80, random.randint(0, 800), random.randint(-150, -50), random.choice([-3,3]), random.randint(2,5))
    asteroids.add(asteroid)
hp_point = GameSprite("health.png", 30,30,random.randint(0, 800), random.randint(0, 600), 0, 0)

    
back = pygame.transform.scale(pygame.image.load('шедлетский.png'),(width,height))

clock = pygame.time.Clock()

game = True
finish = False

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                hurry.speed_x = -5
            elif event.key == pygame.K_RIGHT:
                hurry.speed_x = 5
            elif event.key == pygame.K_SPACE:
                hurry.fire()
                fire_sound.play()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                hurry.speed_x = 0

    if not finish:
        font_hp_render = font_hp.render(f'HP:{hurry.hp} ', True , lemon)
        font_enemy_render = font_enemy.render(f'Killed enemies: {score}', True,lemon)
        screen.blit(back, (0, 0))
        screen.blit(font_hp_render, (10, 50))
        screen.blit(font_enemy_render, (10, 80))
        hp_point.draw_image()
        hurry.update()
        hurry.draw_image()
        enemies.update()
        enemies.draw(screen)
        bullets.update()
        bullets.draw(screen)
        asteroids.update()
        asteroids.draw(screen)

        
        if pygame.sprite.spritecollide(hurry, enemies, True):
            if hurry.hp > 1:
                hurry.hp -= 1
                enemy = Enemy('1x1x1x1.png', 70 ,70, random.randint(0,700), -40, 0 , random.randint(2,4))
                enemies.add(enemy)
                boom_sound.play()
            else:
                finish = True
                boom_sound.play()
                screen.blit(other_sprite,(300,300))
                pygame.mixer.music.stop()

        if pygame.sprite.groupcollide(bullets, enemies, True, True):
            score += 1
            enemy = Enemy("1x1x1x1.png", 100, 100, random.randint(0, 800), -50, 0, random.randint(3,7))    
            enemies.add(enemy)

        if pygame.sprite.spritecollide(hp_point, enemies,True ):
            score += 1
            hp_point.rect.x= random.randint(200,600)
            hp_point.rect.y= random.randint(100,400)

        if pygame.sprite.spritecollide(hurry, asteroids, False):
            hurry.hp -= 3
            if hurry.hp <= 0:
                finish = True

        pygame.display.update()
        clock.tick(60)
    else:
        screen.blit(text_win, (300, 300))
        pygame.display.update
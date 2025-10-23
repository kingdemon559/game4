import pygame
import random
import sys

WIDTH, HEIGHT = 500, 600
FPS = 60
PLAYER_SPEED = 6
ENEMY_BASE_SPEED = 3
SPAWN_INTERVAL = 30
FONT_SIZE = 32

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 180, 0)
GREEN = (0, 180, 0)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the enemies")
clock = pygame.time.Clock()
font = pygame.font.Font(None, FONT_SIZE)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = 50
        self.image = pygame.Surface((self.size, self.size))
        self.rect = self.image.get_rect(midbottom=(WIDTH / 2, HEIGHT / 2))
        self.speed = PLAYER_SPEED

    def update(self, keys=None):
        if keys is None:
            return
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = random.randint(30, 50)
        self.image = pygame.Surface((self.size, self.size))
        self.image.fill(RED)
        self.rect = self.image.get_rect(midbottom=(WIDTH / 2, HEIGHT / 2), - self.size)
        self.speed = speed

    def update(self, keys=None):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()

class Game:
    def __init__(self):
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.player = Player()
        self.all_sprites.add(self.player)

        self.spawn_timer = 0
        self.spawn_interval = SPAWN_INTERVAL
        self.enemy_base_speed = ENEMY_BASE_SPEED

        self.score = 0
        self.running = True
        self.game_over = False

    def reset(self):
        self.all_sprites.empty()
        self.enemies.empty()
        self.player = Player()
        self.all_sprites.add(self.player)
        self.spawn_timer = 0
        self.spawn_interval = SPAWN_INTERVAL
        self.score = 0
        self.game_over_state = False


        def spawn_enemy(self):
            speed = self.enemy_base_speed + self.score // 500
            enemy = Enemy(speed)
            self.enemies.add(enemy)


            self.all_sprites.add(enemy)

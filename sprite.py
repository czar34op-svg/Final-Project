import pygame
from config import *


class Wall:
    def __init__(self, x, y):
        self.grid_x = x
        self.grid_y = y

        self.rect = pygame.Rect(
            MAP_OFFSET_X + x * TILE_SIZE,
            MAP_OFFSET_Y + y * TILE_SIZE,
            TILE_SIZE,
            TILE_SIZE
        )


class Cheese:
    def __init__(self, tile_x, tile_y, cheese_type="normal"):
        self.x = MAP_OFFSET_X + tile_x * TILE_SIZE + TILE_SIZE // 2
        self.y = MAP_OFFSET_Y + tile_y * TILE_SIZE + TILE_SIZE // 2

        self.cheese_type = cheese_type

        self.rect = pygame.Rect(
            self.x - CHEESE_SIZE // 2,
            self.y - CHEESE_SIZE // 2,
            CHEESE_SIZE,
            CHEESE_SIZE
        )

    def draw(self, screen):
        if self.cheese_type == "power":
            color = CHEESE_YELLOW
            border_color = ORANGE
            size = 11
        else:
            color = CHEESE_WHITE
            border_color = GRAY
            size = 8

        points = [
            (self.x - size, self.y + size - 1),
            (self.x + size, self.y),
            (self.x - size, self.y - size + 1)
        ]

        pygame.draw.polygon(screen, color, points)
        pygame.draw.polygon(screen, border_color, points, 2)

        pygame.draw.circle(screen, border_color, (self.x - 2, self.y), 2)
        pygame.draw.circle(screen, border_color, (self.x - 5, self.y - 4), 2)

class Player:
    def __init__(self, tile_x, tile_y):
        self.x = MAP_OFFSET_X + tile_x * TILE_SIZE + TILE_SIZE // 2
        self.y = MAP_OFFSET_Y + tile_y * TILE_SIZE + TILE_SIZE // 2

        self.direction = "right"

        self.rect = pygame.Rect(
            self.x - PLAYER_SIZE // 2,
            self.y - PLAYER_SIZE // 2,
            PLAYER_SIZE,
            PLAYER_SIZE
        )

    def set_direction(self, direction):
        self.direction = direction

    def move(self, walls, tunnel_rows):
        dx = 0
        dy = 0

        if self.direction == "right":
            dx = 1
        elif self.direction == "left":
            dx = -1
        elif self.direction == "up":
            dy = -1
        elif self.direction == "down":
            dy = 1

        old_x = self.x
        old_y = self.y

        self.x += dx * PLAYER_SPEED
        self.y += dy * PLAYER_SPEED
        self.rect.center = (self.x, self.y)

        for tunnel_row in tunnel_rows:
            tunnel_y = MAP_OFFSET_Y + tunnel_row * TILE_SIZE + TILE_SIZE // 2

            if abs(self.y - tunnel_y) < TILE_SIZE // 2:
                if self.x < MAP_OFFSET_X:
                    self.x = MAP_OFFSET_X + MAP_COLS * TILE_SIZE
                    self.rect.center = (self.x, self.y)
                    return

                if self.x > MAP_OFFSET_X + MAP_COLS * TILE_SIZE:
                    self.x = MAP_OFFSET_X
                    self.rect.center = (self.x, self.y)
                    return

        for wall in walls:
            if self.rect.colliderect(wall.rect):
                self.x = old_x
                self.y = old_y
                self.rect.center = (self.x, self.y)
                break

    def draw(self, screen):
    
     if self.direction == "right":
        self.draw_right(screen)
     elif self.direction == "left":
        self.draw_left(screen)
     elif self.direction == "up":
        self.draw_up(screen)
     elif self.direction == "down":
        self.draw_down(screen)

    def draw_right(self, screen):
        body = pygame.Rect(self.rect.x, self.rect.y + 3, self.rect.width, self.rect.height - 6)
        head = (self.rect.right - 2, self.rect.centery)

        pygame.draw.ellipse(screen, GRAY, body)

        pygame.draw.circle(screen, GRAY, head, 8)

        pygame.draw.circle(screen, PINK, (head[0] - 4, head[1] - 8), 4)
        pygame.draw.circle(screen, PINK, (head[0] - 4, head[1] + 8), 4)

        pygame.draw.circle(screen, DARK_GRAY, (head[0] + 2, head[1] - 2), 2)

        pygame.draw.circle(screen, PINK, (head[0] + 8, head[1]), 3)

        pygame.draw.line(screen, DARK_GRAY, (head[0] + 8, head[1]), (head[0] + 13, head[1] - 3), 1)
        pygame.draw.line(screen, DARK_GRAY, (head[0] + 8, head[1]), (head[0] + 13, head[1] + 3), 1)

        pygame.draw.line(
            screen,
            PINK,
            (self.rect.left + 2, self.rect.centery),
            (self.rect.left - 18, self.rect.centery - 10),
            3
        )

    def draw_left(self, screen):
        body = pygame.Rect(self.rect.x, self.rect.y + 3, self.rect.width, self.rect.height - 6)
        head = (self.rect.left + 2, self.rect.centery)

        pygame.draw.ellipse(screen, GRAY, body)

        pygame.draw.circle(screen, GRAY, head, 8)

        pygame.draw.circle(screen, PINK, (head[0] + 4, head[1] - 8), 4)
        pygame.draw.circle(screen, PINK, (head[0] + 4, head[1] + 8), 4)

        pygame.draw.circle(screen, DARK_GRAY, (head[0] - 2, head[1] - 2), 2)

        pygame.draw.circle(screen, PINK, (head[0] - 8, head[1]), 3)

        pygame.draw.line(screen, DARK_GRAY, (head[0] - 8, head[1]), (head[0] - 13, head[1] - 3), 1)
        pygame.draw.line(screen, DARK_GRAY, (head[0] - 8, head[1]), (head[0] - 13, head[1] + 3), 1)

        pygame.draw.line(
            screen,
            PINK,
            (self.rect.right - 2, self.rect.centery),
            (self.rect.right + 18, self.rect.centery - 10),
            3
        )

    def draw_up(self, screen):
        body = pygame.Rect(self.rect.x + 3, self.rect.y, self.rect.width - 6, self.rect.height)
        head = (self.rect.centerx, self.rect.top + 2)

        pygame.draw.ellipse(screen, GRAY, body)

        pygame.draw.circle(screen, GRAY, head, 8)

        pygame.draw.circle(screen, PINK, (head[0] - 8, head[1] + 4), 4)
        pygame.draw.circle(screen, PINK, (head[0] + 8, head[1] + 4), 4)

        pygame.draw.circle(screen, DARK_GRAY, (head[0] - 2, head[1] - 2), 2)

        pygame.draw.circle(screen, PINK, (head[0], head[1] - 8), 3)

        pygame.draw.line(screen, DARK_GRAY, (head[0], head[1] - 8), (head[0] - 3, head[1] - 13), 1)
        pygame.draw.line(screen, DARK_GRAY, (head[0], head[1] - 8), (head[0] + 3, head[1] - 13), 1)

        pygame.draw.line(
            screen,
            PINK,
            (self.rect.centerx, self.rect.bottom - 2),
            (self.rect.centerx - 10, self.rect.bottom + 18),
            3
        )

    def draw_down(self, screen):
        body = pygame.Rect(self.rect.x + 3, self.rect.y, self.rect.width - 6, self.rect.height)
        head = (self.rect.centerx, self.rect.bottom - 2)

        pygame.draw.ellipse(screen, GRAY, body)

        pygame.draw.circle(screen, GRAY, head, 8)

        pygame.draw.circle(screen, PINK, (head[0] - 8, head[1] - 4), 4)
        pygame.draw.circle(screen, PINK, (head[0] + 8, head[1] - 4), 4)

        pygame.draw.circle(screen, DARK_GRAY, (head[0] - 2, head[1] + 2), 2)

        pygame.draw.circle(screen, PINK, (head[0], head[1] + 8), 3)

        pygame.draw.line(screen, DARK_GRAY, (head[0], head[1] + 8), (head[0] - 3, head[1] + 13), 1)
        pygame.draw.line(screen, DARK_GRAY, (head[0], head[1] + 8), (head[0] + 3, head[1] + 13), 1)

        pygame.draw.line(
            screen,
            PINK,
            (self.rect.centerx, self.rect.top + 2),
            (self.rect.centerx - 10, self.rect.top - 18),
            3
        )

class Cat:
    def __init__(self, tile_x, tile_y, fur_color, speed, personality="chaser"):
        self.x = MAP_OFFSET_X + tile_x * TILE_SIZE + TILE_SIZE // 2
        self.y = MAP_OFFSET_Y + tile_y * TILE_SIZE + TILE_SIZE // 2
        self.spawn_x = self.x
        self.spawn_y = self.y
        

        self.fur_color = fur_color
        self.speed = speed
        self.personality = personality

        self.active = True
        self.hidden_timer = 0



        self.rect = pygame.Rect(
            self.x - CAT_SIZE // 2,
            self.y - CAT_SIZE // 2,
            CAT_SIZE,
            CAT_SIZE
        )

        self.direction = "left"
        self.move_timer = 0

    def draw_right(self, screen):
     self.active = False
     self.hidden_timer = POWER_TIME

    def disappear(self):
        self.active = False
        self.hidden_timer = POWER_TIME

    def can_move(self, dx, dy, walls):
        test_rect = self.rect.copy()
        test_rect.x += dx * self.speed
        test_rect.y += dy * self.speed

        for wall in walls:
            if test_rect.colliderect(wall.rect):
                return False

        return True

    def move_in_direction(self, dx, dy):
        self.x += dx * self.speed
        self.y += dy * self.speed
        self.rect.center = (self.x, self.y)

    def update(self, walls, player):
        if not self.active:
            self.hidden_timer -= 1

            if self.hidden_timer <= 0:
                self.active = True
                self.x = self.spawn_x
                self.y = self.spawn_y
                self.rect.center = (self.x, self.y)

            return

        directions = [
            ("right", 1, 0),
            ("left", -1, 0),
            ("down", 0, 1),
            ("up", 0, -1)
        ]

        possible_moves = []

        for name, dx, dy in directions:
            if self.can_move(dx, dy, walls):
                future_x = self.x + dx * self.speed
                future_y = self.y + dy * self.speed

                distance_to_player = abs(future_x - player.x) + abs(future_y - player.y)

                if self.personality == "chaser":
                    score = distance_to_player

                elif self.personality == "ambusher":
                    target_x = player.x
                    target_y = player.y

                    if player.direction == "right":
                        target_x += TILE_SIZE * 3
                    elif player.direction == "left":
                        target_x -= TILE_SIZE * 3
                    elif player.direction == "up":
                        target_y -= TILE_SIZE * 3
                    elif player.direction == "down":
                        target_y += TILE_SIZE * 3

                    score = abs(future_x - target_x) + abs(future_y - target_y)

                elif self.personality == "wanderer":
                    score = distance_to_player

                    if self.move_timer % 60 < 20:
                        score += abs(future_x - self.x) * 0.5

                else:
                    score = distance_to_player

                possible_moves.append((score, name, dx, dy))

        if len(possible_moves) == 0:
            return

        possible_moves.sort(key=lambda item: item[0])

        if self.personality == "wanderer" and len(possible_moves) > 1:
            self.move_timer += 1

            if self.move_timer % 50 < 15:
                _, self.direction, dx, dy = possible_moves[1]
            else:
                _, self.direction, dx, dy = possible_moves[0]
        else:
            _, self.direction, dx, dy = possible_moves[0]

        self.move_in_direction(dx, dy)

    def draw(self, screen):
        if not self.active:
            return

        if self.direction == "right":
            self.draw_right(screen)
        elif self.direction == "left":
            self.draw_left(screen)
        elif self.direction == "up":
            self.draw_up(screen)
        elif self.direction == "down":
            self.draw_down(screen)

    def draw_right(self, screen):
        body = pygame.Rect(self.rect.x - 4, self.rect.y + 4, self.rect.width, self.rect.height - 4)
        head = (self.rect.right - 2, self.rect.centery)

        pygame.draw.ellipse(screen, self.fur_color, body)
        pygame.draw.circle(screen, self.fur_color, head, 8)

        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] - 5, head[1] - 6),
            (head[0] - 1, head[1] - 14),
            (head[0] + 2, head[1] - 5)
        ])
        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] - 5, head[1] + 6),
            (head[0] - 1, head[1] + 14),
            (head[0] + 2, head[1] + 5)
        ])

        pygame.draw.circle(screen, WHITE, (head[0] + 2, head[1] - 3), 2)
        pygame.draw.circle(screen, WHITE, (head[0] + 2, head[1] + 3), 2)
        pygame.draw.circle(screen, BLACK, (head[0] + 3, head[1] - 3), 1)
        pygame.draw.circle(screen, BLACK, (head[0] + 3, head[1] + 3), 1)

        pygame.draw.circle(screen, PINK, (head[0] + 7, head[1]), 2)

        pygame.draw.line(screen, BLACK, (head[0] + 7, head[1]), (head[0] + 12, head[1] - 3), 1)
        pygame.draw.line(screen, BLACK, (head[0] + 7, head[1]), (head[0] + 12, head[1] + 3), 1)

        pygame.draw.arc(screen, self.fur_color, (body.left - 18, body.centery - 8, 25, 20), 0.3, 2.4, 3)

    def draw_left(self, screen):
        body = pygame.Rect(self.rect.x + 4, self.rect.y + 4, self.rect.width, self.rect.height - 4)
        head = (self.rect.left + 2, self.rect.centery)

        pygame.draw.ellipse(screen, self.fur_color, body)
        pygame.draw.circle(screen, self.fur_color, head, 8)

        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] + 5, head[1] - 6),
            (head[0] + 1, head[1] - 14),
            (head[0] - 2, head[1] - 5)
        ])
        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] + 5, head[1] + 6),
            (head[0] + 1, head[1] + 14),
            (head[0] - 2, head[1] + 5)
        ])

        pygame.draw.circle(screen, WHITE, (head[0] - 2, head[1] - 3), 2)
        pygame.draw.circle(screen, WHITE, (head[0] - 2, head[1] + 3), 2)
        pygame.draw.circle(screen, BLACK, (head[0] - 3, head[1] - 3), 1)
        pygame.draw.circle(screen, BLACK, (head[0] - 3, head[1] + 3), 1)

        pygame.draw.circle(screen, PINK, (head[0] - 7, head[1]), 2)

        pygame.draw.line(screen, BLACK, (head[0] - 7, head[1]), (head[0] - 12, head[1] - 3), 1)
        pygame.draw.line(screen, BLACK, (head[0] - 7, head[1]), (head[0] - 12, head[1] + 3), 1)

        pygame.draw.arc(screen, self.fur_color, (body.right - 5, body.centery - 8, 25, 20), 0.8, 3.8, 3)

    def draw_up(self, screen):
        body = pygame.Rect(self.rect.x + 3, self.rect.y + 4, self.rect.width - 6, self.rect.height)
        head = (self.rect.centerx, self.rect.top + 2)

        pygame.draw.ellipse(screen, self.fur_color, body)
        pygame.draw.circle(screen, self.fur_color, head, 8)

        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] - 6, head[1] + 3),
            (head[0] - 10, head[1] - 7),
            (head[0] - 2, head[1] - 2)
        ])
        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] + 6, head[1] + 3),
            (head[0] + 10, head[1] - 7),
            (head[0] + 2, head[1] - 2)
        ])

        pygame.draw.circle(screen, WHITE, (head[0] - 3, head[1] - 2), 2)
        pygame.draw.circle(screen, WHITE, (head[0] + 3, head[1] - 2), 2)
        pygame.draw.circle(screen, BLACK, (head[0] - 3, head[1] - 2), 1)
        pygame.draw.circle(screen, BLACK, (head[0] + 3, head[1] - 2), 1)

        pygame.draw.circle(screen, PINK, (head[0], head[1] - 7), 2)

        pygame.draw.arc(screen, self.fur_color, (body.centerx - 8, body.bottom - 5, 16, 25), 3.6, 5.8, 3)

    def draw_down(self, screen):
        body = pygame.Rect(self.rect.x + 3, self.rect.y - 4, self.rect.width - 6, self.rect.height)
        head = (self.rect.centerx, self.rect.bottom - 2)

        pygame.draw.ellipse(screen, self.fur_color, body)
        pygame.draw.circle(screen, self.fur_color, head, 8)

        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] - 6, head[1] - 3),
            (head[0] - 10, head[1] + 7),
            (head[0] - 2, head[1] + 2)
        ])
        pygame.draw.polygon(screen, self.fur_color, [
            (head[0] + 6, head[1] - 3),
            (head[0] + 10, head[1] + 7),
            (head[0] + 2, head[1] + 2)
        ])

        pygame.draw.circle(screen, WHITE, (head[0] - 3, head[1] + 2), 2)
        pygame.draw.circle(screen, WHITE, (head[0] + 3, head[1] + 2), 2)
        pygame.draw.circle(screen, BLACK, (head[0] - 3, head[1] + 2), 1)
        pygame.draw.circle(screen, BLACK, (head[0] + 3, head[1] + 2), 1)

        pygame.draw.circle(screen, PINK, (head[0], head[1] + 7), 2)

        pygame.draw.arc(screen, self.fur_color, (body.centerx - 8, body.top - 18, 16, 25), 0.4, 2.6, 3)
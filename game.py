import pygame
import sys
import random
from config import *
from sprite import Player, Wall, Cheese, Cat


class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Final Project")

        self.clock = pygame.time.Clock()
        self.running = True

        self.font = pygame.font.SysFont(None, 32)
        self.big_font = pygame.font.SysFont(None, 60)

        self.walls = []
        self.cheeses = []
        self.cats = []
        self.player = None
        self.level = None
        self.level_number = 0
        self.tunnel_rows = []

        self.score = 0
        self.total_cheese = 0
        self.game_state = "playing"

        self.create_level()

    def create_level(self):
        self.level_number = random.randint(0, len(LEVELS) - 1)
        self.level = LEVELS[self.level_number]

        self.walls = []
        self.cheeses = []
        self.cats = []
        self.player = None

        self.score = 0
        self.total_cheese = 0
        self.game_state = "playing"

        for row_index, row in enumerate(self.level):
            for col_index, cell in enumerate(row):
                if cell == "1":
                    self.walls.append(Wall(col_index, row_index))
                elif cell == "P":
                    self.player = Player(col_index, row_index)
                elif cell == "C":
                 self.cheeses.append(Cheese(col_index, row_index, "normal"))
                elif cell == "Y":
                  self.cheeses.append(Cheese(col_index, row_index, "power"))

        for cheese in self.cheeses:
            if cheese.cheese_type == "normal":
                self.total_cheese += 1

        self.tunnel_rows = self.find_tunnel_rows()
        self.create_cats()

    def create_cats(self):
        if self.level_number == 0:
            self.add_cat(3, 3, ORANGE, CAT_FAST_SPEED, "chaser")
            self.add_cat(20, 5, WHITE, CAT_MEDIUM_SPEED, "ambusher")
            self.add_cat(20, 15, BROWN, CAT_SLOW_SPEED, "wanderer")

        elif self.level_number == 1:
            self.add_cat(3, 10, BROWN, CAT_SLOW_SPEED, "wanderer")
            self.add_cat(20, 10, ORANGE, CAT_FAST_SPEED, "chaser")
            self.add_cat(12, 3, DARK_CAT, CAT_MEDIUM_SPEED, "ambusher")

        elif self.level_number == 2:
            self.add_cat(5, 5, WHITE, CAT_MEDIUM_SPEED, "ambusher")
            self.add_cat(19, 13, BROWN, CAT_SLOW_SPEED, "wanderer")
            self.add_cat(12, 15, ORANGE, CAT_FAST_SPEED, "chaser")

    def add_cat(self, tile_x, tile_y, color, speed, personality):
        safe_x, safe_y = self.find_safe_cat_tile(tile_x, tile_y)
        self.cats.append(Cat(safe_x, safe_y, color, speed, personality))

    def find_tunnel_rows(self):
        tunnel_rows = []

        for row_index, row in enumerate(self.level):
            if row[0] == "0" and row[-1] == "0":
                tunnel_rows.append(row_index)

        return tunnel_rows

    def is_wall(self, x, y):
        if y < 0 or y >= len(self.level):
            return False

        if x < 0 or x >= len(self.level[y]):
            return False

        return self.level[y][x] == "1"

    def is_open_tile(self, x, y):
        if y < 0 or y >= len(self.level):
            return False

        if x < 0 or x >= len(self.level[y]):
            return False

        return self.level[y][x] != "1"

    def open_neighbors_count(self, x, y):
        count = 0

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        for dx, dy in directions:
            if self.is_open_tile(x + dx, y + dy):
                count += 1

        return count

    def find_safe_cat_tile(self, preferred_x, preferred_y):
        player_tile_x = int((self.player.x - MAP_OFFSET_X) // TILE_SIZE)
        player_tile_y = int((self.player.y - MAP_OFFSET_Y) // TILE_SIZE)

        candidates = []

        for y, row in enumerate(self.level):
            for x, cell in enumerate(row):
                if cell != "1":
                    distance_to_player = abs(x - player_tile_x) + abs(y - player_tile_y)
                    distance_to_preferred = abs(x - preferred_x) + abs(y - preferred_y)

                    if distance_to_player >= 6 and self.open_neighbors_count(x, y) >= 2:
                        candidates.append((distance_to_preferred, x, y))

        if len(candidates) == 0:
            return preferred_x, preferred_y

        candidates.sort(key=lambda item: item[0])
        _, safe_x, safe_y = candidates[0]

        return safe_x, safe_y

    def draw_walls(self):
        for wall in self.walls:
            x = wall.grid_x
            y = wall.grid_y

            left = MAP_OFFSET_X + x * TILE_SIZE
            top = MAP_OFFSET_Y + y * TILE_SIZE
            right = left + TILE_SIZE
            bottom = top + TILE_SIZE

            if not self.is_wall(x, y - 1):
                pygame.draw.line(self.screen, WALL_COLOR, (left, top), (right, top), WALL_LINE_WIDTH)

            if not self.is_wall(x, y + 1):
                pygame.draw.line(self.screen, WALL_COLOR, (left, bottom), (right, bottom), WALL_LINE_WIDTH)

            if not self.is_wall(x - 1, y):
                pygame.draw.line(self.screen, WALL_COLOR, (left, top), (left, bottom), WALL_LINE_WIDTH)

            if not self.is_wall(x + 1, y):
                pygame.draw.line(self.screen, WALL_COLOR, (right, top), (right, bottom), WALL_LINE_WIDTH)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.player.set_direction("right")
                elif event.key == pygame.K_LEFT:
                    self.player.set_direction("left")
                elif event.key == pygame.K_UP:
                    self.player.set_direction("up")
                elif event.key == pygame.K_DOWN:
                    self.player.set_direction("down")
                elif event.key == pygame.K_r:
                    self.create_level()

    def update(self):
        if self.game_state != "playing":
            return

        self.player.move(self.walls, self.tunnel_rows)

        for cat in self.cats:
            cat.update(self.walls, self.player)

        for cheese in self.cheeses[:]:
            if self.player.rect.colliderect(cheese.rect):
                self.cheeses.remove(cheese)

                if cheese.cheese_type == "normal":
                    self.score += 1

                elif cheese.cheese_type == "power":
                    for cat in self.cats:
                        cat.disappear()

        for cat in self.cats:
            if cat.active and self.player.rect.colliderect(cat.rect):
                self.game_state = "game_over"

        if self.score == self.total_cheese:
            self.game_state = "win"

    def draw_hud(self):
        text = self.font.render(
            f"Cheese: {self.score}/{self.total_cheese}    Level: {self.level_number + 1}    Press R for new level",
            True,
            WHITE
        )
        self.screen.blit(text, (20, 10))

    def draw_message(self):
        if self.game_state == "game_over":
            message = self.big_font.render("GAME OVER", True, WHITE)
            info = self.font.render("Press R to restart", True, WHITE)

            self.screen.blit(message, (SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 - 40))
            self.screen.blit(info, (SCREEN_WIDTH // 2 - 90, SCREEN_HEIGHT // 2 + 15))

        elif self.game_state == "win":
            message = self.big_font.render("YOU WIN!", True, WHITE)
            info = self.font.render("Press R for another level", True, WHITE)

            self.screen.blit(message, (SCREEN_WIDTH // 2 - 110, SCREEN_HEIGHT // 2 - 40))
            self.screen.blit(info, (SCREEN_WIDTH // 2 - 125, SCREEN_HEIGHT // 2 + 15))

    def draw(self):
        self.screen.fill(BLACK)

        self.draw_walls()

        for cheese in self.cheeses:
            cheese.draw(self.screen)

        for cat in self.cats:
            cat.draw(self.screen)

        self.player.draw(self.screen)

        self.draw_hud()
        self.draw_message()

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

        pygame.quit()
        sys.exit()
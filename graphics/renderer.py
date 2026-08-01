import pygame
from dungeon_and_dragons.graphics.colors import COLORS
from dungeon_and_dragons.models.entity import Entity



class Renderer:
    def __init__(self, screen, game_state):
        self.screen = screen
        self.state = game_state
        self.tile_size = 20  # Размер одного тайла в пикселях
        self.items_on_floor = []


    def update_fog_of_war(self):
        dungeon = self.state.dungeon
        player = self.state.player

        if not dungeon or not player:  # если игрока или уровня не существует, вернуть
            return

        for dy in range(-1, 2):     # открытие коридоров вокруг игрока
            for dx in range(-1, 2):
                dungeon.explored.add((player.x + dx, player.y + dy))

        for (rx, ry, rw, rh) in dungeon.rooms: # открытие комнат
            if rx <= player.x < rx + rw and ry <= player.y < ry + rh:   # проверка, находится ли игрок внутри комнаты
                for y in range(ry - 1, ry + rh + 1):    # открыть всю комнату с запасом тайлов-границ комнаты
                    for x in range(rx - 1, rx + rw + 1):
                        dungeon.explored.add((x, y))



    def render(self):
        self.screen.fill((0, 0, 0))  # Заливка экрана черным фоном

        self.update_fog_of_war()

        # 1. Рисуем карту
        dungeon = self.state.dungeon
        if dungeon:
            y = 0
            for i in dungeon.matrix:
                x = 0
                for tile in i:
                    if (x, y) in dungeon.explored:
                        if tile == 1:
                            color = COLORS['floor']
                        else:
                            color = COLORS['wall']
                        pygame.draw.rect(self.screen, color, [x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size])
                    x += 1
                y += 1





        # 2. Рисуем монстров
        for monster in self.state.monsters:
            if monster.is_alive and dungeon and (monster.x, monster.y) in dungeon.explored:
                x = monster.x * self.tile_size + self.tile_size // 2
                y = monster.y * self.tile_size + self.tile_size // 2
                radius = self.tile_size // 2
                pygame.draw.circle(self.screen, COLORS['monster'], [x, y], radius)






        # 3. Рисуем игрока
        if self.state.player:
            # узнаем координаты x и y игрока и рисуем круг на его месте
            player = self.state.player
            x = player.x * self.tile_size + self.tile_size // 2
            y = player.y * self.tile_size + self.tile_size // 2
            radius = self.tile_size // 2
            pygame.draw.circle(self.screen, COLORS['player'], [x, y], radius)


        for i in self.items_on_floor: # i 0 индекс - x, 1 - y, 2 - сам предмет
            x_item = i[0] * self.tile_size + self.tile_size // 2
            y_item = i[1] * self.tile_size + self.tile_size // 2
            pygame.draw.circle(self.screen, (0, 0, 0), [x_item, y_item], 15)






        # 4. Панель статов (простой текст)
        font = pygame.font.SysFont(None, 24)
        if self.state.player:
            stats_text = f"HP: {player.hp}, {player.max_hp}, ATTK: {player.attack_power}, DEF: {player.defense}"# здесь в переменную stats_text нужно сохранить единую строку, в которой будет хп персонажа (текущее и максимальное), атака и защита
            surface = font.render(stats_text, True, (255, 255, 255))
            self.screen.blit(surface, (10, 10))



        # 5. Лог (последние 3 сообщения)
        if self.state.message_log:
            log_font = pygame.font.SysFont(None, 20)
            messages = self.state.message_log[-3:]
            for i, msg in enumerate(messages):
                surf = log_font.render(msg, True, (200, 200, 200))
                self.screen.blit(surf, (10, self.screen.get_height() - 60 + i * 20))


# matrix = [
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]



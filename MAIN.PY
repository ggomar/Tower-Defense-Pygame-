import pygame
import heapq
import time
import math
import random

# Colors
Black = (0, 0, 0)
White = (255, 255, 255)
Red = (255, 60, 60)
Yellow = (255, 255, 0)
Green = (60, 255, 60)
Grass = (34, 139, 34)  # Forest Green
Brown = (139, 69, 19)
Blue = (60, 60, 255)
Orange = (255, 165, 0)
Purple = (128, 0, 128)
Grey = (200, 200, 200)
DarkGrey = (50, 50, 50)
Gold = (255, 215, 0)
Cyan = (0, 255, 255)
Pink = (255, 182, 193)
DarkGreen = (0, 100, 0)

WIDTH = 800
HEIGHT = 850
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.font.init()
FONT = pygame.font.SysFont('Arial', 24)
LARGE_FONT = pygame.font.SysFont('Arial', 32, bold=True)


class Node:
    def __init__(self, row, col, width, total_rows):
        self.row = row
        self.col = col
        self.x = col * width
        self.y = row * width
        self.center_x = self.x + width // 2
        self.center_y = self.y + width // 2
        self.width = width
        self.total_rows = total_rows
        self.color = Grass
        self.neighbors = []

        # Decoration
        self.decoration = None
        rand_val = random.random()
        if rand_val < 0.1: self.decoration = 'tree'
        elif rand_val < 0.15: self.decoration = 'flower'

        # Tower attributes
        self.level = 1
        self.range = 150
        self.damage = 1
        self.last_shot_time = 0
        self.cooldown = 0.5
        self.upgrade_cost = 90

    def Get_Position(self):
        return self.row, self.col

    def Is_Tower(self):
        return self.color == DarkGrey

    def Start(self):
        return self.color == Blue

    def Goal(self):
        return self.color == Orange

    def ResetNode(self):
        self.color = Grass
        self.level = 1
        self.damage = 1
        self.range = 150
        self.cooldown = 0.5
        self.upgrade_cost = 90

    def Make_Tower(self):
        self.color = DarkGrey

    def Make_Start(self):
        self.color = Blue

    def Make_Goal(self):
        self.color = Orange

    def Make_Path(self):
        if self.color != Blue and self.color != Orange and not self.Is_Tower():
            self.color = Brown

    def upgrade(self):
        self.level += 1
        self.damage += 1
        self.range += 20
        self.cooldown = max(0.1, self.cooldown - 0.05)
        self.upgrade_cost += 90

    def Draw(self, win):
        # Draw Base Color
        pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))
        
        # Draw Decoration (Only on Grass)
        if self.color == Grass:
            if self.decoration == 'tree':
                # Trunk
                pygame.draw.rect(win, Brown, (self.x + self.width//2 - 2, self.y + self.width//2, 4, self.width//2))
                # Leaves
                pygame.draw.circle(win, DarkGreen, (self.center_x, self.center_y - 2), self.width//3)
            elif self.decoration == 'flower':
                # Stem
                pygame.draw.line(win, Green, (self.center_x, self.center_y + 5), (self.center_x, self.y + self.width - 2), 2)
                # Petals
                pygame.draw.circle(win, Pink, (self.center_x, self.center_y + 5), 3)
                pygame.draw.circle(win, Yellow, (self.center_x, self.center_y + 5), 1)

        # Advanced visuals: decoration for tower
        if self.Is_Tower():
            pygame.draw.rect(win, Black, (self.x + 4, self.y + 4, self.width - 8, self.width - 8))
            center_color = Grey
            if self.level == 2:
                center_color = Cyan
            elif self.level == 3:
                center_color = Yellow
            elif self.level >= 4:
                center_color = Red

            pygame.draw.circle(win, center_color, (self.center_x, self.center_y), 5 + self.level)

    def __lt__(self, other):
        return False

    def update_neighbors(self, grid):
        self.neighbors = []
        if self.row < self.total_rows - 1 and not grid[self.row + 1][self.col].Is_Tower():
            self.neighbors.append(grid[self.row + 1][self.col])
        if self.row > 0 and not grid[self.row - 1][self.col].Is_Tower():
            self.neighbors.append(grid[self.row - 1][self.col])
        if self.col < self.total_rows - 1 and not grid[self.row][self.col + 1].Is_Tower():
            self.neighbors.append(grid[self.row][self.col + 1])
        if self.col > 0 and not grid[self.row][self.col - 1].Is_Tower():
            self.neighbors.append(grid[self.row][self.col - 1])


class Monster:
    def __init__(self, start_node, path, difficulty):
        self.x = start_node.center_x
        self.y = start_node.center_y
        self.radius = 8
        self.color = Red
        self.path = path
        self.path_index = 0
        self.speed = 2

        if difficulty == 1:
            self.max_health = 50
            self.regen = False
        elif difficulty == 3:
            self.max_health = 200
            self.regen = True
            self.speed = 4
        else:
            self.max_health = 100
            self.regen = False

        self.health = self.max_health
        self.last_regen_time = time.time()
        self.alive = True
        self.reward = 10 * difficulty

    def move(self):
        if self.path_index < len(self.path):
            target_node = self.path[self.path_index]
            dir_x = target_node.center_x - self.x
            dir_y = target_node.center_y - self.y
            dist = math.sqrt(dir_x ** 2 + dir_y ** 2)

            if dist <= self.speed:
                self.x = target_node.center_x
                self.y = target_node.center_y
                self.path_index += 1
            else:
                self.x += (dir_x / dist) * self.speed
                self.y += (dir_y / dist) * self.speed

        if self.regen and self.alive:
            if time.time() - self.last_regen_time >= 1.0:
                if self.health < self.max_health:
                    self.health = min(self.max_health, self.health + 5)
                self.last_regen_time = time.time()

    def draw(self, win):
        if self.alive:
            pygame.draw.circle(win, (50, 0, 0), (int(self.x) + 1, int(self.y) + 2), self.radius)
            draw_color = self.color
            if self.regen: draw_color = Purple
            pygame.draw.circle(win, draw_color, (int(self.x), int(self.y)), self.radius)
            if self.health < self.max_health:
                pygame.draw.rect(win, Red, (self.x - 10, self.y - 15, 20, 4))
                pygame.draw.rect(win, Green, (self.x - 10, self.y - 15, 20 * (self.health / self.max_health), 4))

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.alive = False
            return True
        return False


def get_mouse_click(pos, rows, width):
    if pos[1] > width: return None, None
    gap = width // rows
    x, y = pos
    row = y // gap
    col = x // gap
    return row, col


def make_grid(rows, width):
    grid = []
    gap = width // rows
    for row in range(rows):
        grid.append([])
        for col in range(rows):
            node = Node(row, col, gap, rows)
            grid[row].append(node)
    return grid


def h(p1, goal_nodes):
    min_dist = float('inf')
    x1, y1 = p1
    for g in goal_nodes:
        x2, y2 = g.Get_Position()
        dist = abs(x1 - x2) + abs(y1 - y2)
        if dist < min_dist: min_dist = dist
    return min_dist


def get_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]


def Solve_A_Star(grid, start, goal_nodes):
    start_time = time.perf_counter()
    count = 0
    open_set = []
    heapq.heappush(open_set, (0, count, start))
    came_from = {}
    g_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0
    f_score = {node: float("inf") for row in grid for node in row}
    f_score[start] = h(start.Get_Position(), goal_nodes)
    open_set_hash = {start}

    while open_set:
        current = heapq.heappop(open_set)[2]
        open_set_hash.remove(current)

        if current in goal_nodes:
            end_time = time.perf_counter()
            return get_path(came_from, current), end_time - start_time

        for neighbor in current.neighbors:
            temp_g = g_score[current] + 1
            if temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score[neighbor] = temp_g + h(neighbor.Get_Position(), goal_nodes)
                if neighbor not in open_set_hash:
                    count += 1
                    heapq.heappush(open_set, (f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
    
    end_time = time.perf_counter()
    return [], end_time - start_time


def Solve_Dijkstra(grid, start, goal_nodes):
    start_time = time.perf_counter()
    pq = [(0, start)]
    dist = {node: float("inf") for row in grid for node in row}
    dist[start] = 0
    came_from = {}
    visited = set()

    while pq:
        current_dist, current = heapq.heappop(pq)
        if current in goal_nodes:
            end_time = time.perf_counter()
            return get_path(came_from, current), end_time - start_time
        if current in visited:
            continue
        visited.add(current)
        for neighbor in current.neighbors:
            new_dist = current_dist + 1
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                came_from[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))
    
    end_time = time.perf_counter()
    return [], end_time - start_time

def clear_path(grid):
    for row in grid:
        for node in row:
            if node.color == Brown:
                node.color = Grass

def draw_grid_lines(win, rows, width):
    gap = width // rows
    for i in range(rows):
        pygame.draw.line(win, Grey, (0, i * gap), (width, i * gap))
        pygame.draw.line(win, Grey, (i * gap, 0), (i * gap, width))


def draw_ui(win, width, height, money, lives, algo, difficulty, max_lives, algo_time):
    pygame.draw.rect(win, (30, 30, 30), (0, width, width, height - width))
    money_text = FONT.render(f"Gold: {money}", 1, Gold)
    lives_text = FONT.render(f"Lives: {lives}/{max_lives}", 1, Red)
    algo_text = FONT.render(f"Algo: {algo}", 1, White)
    time_text = FONT.render(f"Time: {algo_time:.4f}s", 1, Cyan)

    diff_name = "Easy"
    diff_color = Green
    if difficulty == 2:
        diff_name = "Med"
        diff_color = Yellow
    elif difficulty == 3:
        diff_name = "Hard"
        diff_color = Red

    diff_text = FONT.render(f"Dif: {diff_name} (1-3)", 1, diff_color)
    upg_text = FONT.render("U: Upg Tow(90g) | B: Exp Base(100g)", 1, Cyan)

    win.blit(money_text, (20, width + 15))
    win.blit(lives_text, (160, width + 15))
    win.blit(algo_text, (300, width + 15))
    win.blit(time_text, (300, width + 45))
    win.blit(diff_text, (500, width + 15))
    win.blit(upg_text, (500, width + 45))


def draw(win, grid, rows, width, height, monsters, towers, money, lives, algo, difficulty, max_lives, algo_time):
    win.fill(Grass)

    for row in grid:
        for node in row:
            node.Draw(win)

    for monster in monsters:
        monster.draw(win)

    draw_ui(win, width, height, money, lives, algo, difficulty, max_lives, algo_time)
    pygame.display.update()


def main(screen, width):
    Rows = 50
    pygame.display.set_caption("Tower Defense PRO - Nature Edition + Metrics")
    grid = make_grid(Rows, width)

    start_point = None
    goal_nodes = []

    running = True
    clock = pygame.time.Clock()

    monsters = []
    towers = []
    spawn_timer = 0
    spawn_delay = 2000

    base_health = 10
    max_base_health = 10
    money = 300
    tower_cost = 50
    current_algo = "A*"
    algo_timer = 0.0
    game_over = False

    difficulty = 2

    while running:
        clock.tick(60)
        current_time = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    current_algo = "A*"
                    clear_path(grid)

                if event.key == pygame.K_d:
                    current_algo = "Dijkstra"
                    clear_path(grid)

                if event.key == pygame.K_1: difficulty = 1
                if event.key == pygame.K_2: difficulty = 2
                if event.key == pygame.K_3: difficulty = 3

                pos = pygame.mouse.get_pos()
                row, col = get_mouse_click(pos, Rows, width)
                if row is not None and 0 <= row < Rows:
                    hover_node = grid[row][col]
                    if event.key == pygame.K_u:
                        if hover_node.Is_Tower():
                            if money >= hover_node.upgrade_cost:
                                money -= hover_node.upgrade_cost
                                hover_node.upgrade()
                    if event.key == pygame.K_b:
                        if hover_node.Goal():
                            if len(goal_nodes) < 4:
                                if money >= 100:
                                    expanded = False
                                    for neighbor in hover_node.neighbors:
                                        if neighbor.color == Grass:
                                            neighbor.Make_Goal()
                                            goal_nodes.append(neighbor)
                                            money -= 100
                                            base_health += 10
                                            max_base_health += 10
                                            for r in grid: 
                                                for n in r: n.update_neighbors(grid)
                                            expanded = True
                                            break

            if pygame.mouse.get_pressed()[0] and not game_over:
                pos = pygame.mouse.get_pos()
                row, col = get_mouse_click(pos, Rows, width)
                if row is not None and 0 <= row < Rows and 0 <= col < Rows:
                    node = grid[row][col]
                    if not start_point and node not in goal_nodes:
                        start_point = node
                        start_point.Make_Start()
                    elif not goal_nodes and node != start_point:
                        node.Make_Goal()
                        goal_nodes.append(node)
                    elif node not in goal_nodes and node != start_point and not node.Is_Tower():
                        if money >= tower_cost:
                            money -= tower_cost
                            node.Make_Tower()
                            towers.append(node)
                            for r in grid: 
                                for n in r: n.update_neighbors(grid)

            if pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                row, col = get_mouse_click(pos, Rows, width)
                if row is not None and 0 <= row < Rows and 0 <= col < Rows:
                    node = grid[row][col]
                    if node.Is_Tower():
                        money += tower_cost // 2
                        towers.remove(node)
                    if node in goal_nodes:
                        goal_nodes.remove(node)
                    node.ResetNode()
                    if node == start_point: start_point = None
                    for r in grid:
                        for n in r: n.update_neighbors(grid)

        if start_point and goal_nodes and not game_over:
            current_delay = spawn_delay
            if difficulty == 3: current_delay = 500

            if current_time - spawn_timer > current_delay:
                # 1. Clear old path for clarity
                clear_path(grid)

                # 2. Find new path + measure time
                path, duration = [], 0
                if current_algo == "A*":
                    path, duration = Solve_A_Star(grid, start_point, goal_nodes)
                else:
                    path, duration = Solve_Dijkstra(grid, start_point, goal_nodes)
                
                algo_timer = duration # Update Timer for UI

                if path:
                    for node in path:
                        node.Make_Path()
                    monsters.append(Monster(start_point, path, difficulty))
                    spawn_timer = current_time

            for monster in monsters[:]:
                monster.move()
                reached = False
                for goal in goal_nodes:
                    dist_to_goal = math.sqrt((monster.x - goal.center_x) ** 2 + (monster.y - goal.center_y) ** 2)
                    if dist_to_goal < 10:
                        reached = True
                        break
                if reached:
                    monsters.remove(monster)
                    base_health -= 1
                    if base_health <= 0:
                        game_over = True
                    continue

            for tower in towers:
                if current_time / 1000 - tower.last_shot_time >= tower.cooldown:
                    target = None
                    min_dist = float('inf')
                    for monster in monsters:
                        if not monster.alive: continue
                        dist = math.sqrt((tower.center_x - monster.x) ** 2 + (tower.center_y - monster.y) ** 2)
                        if dist <= tower.range and dist < min_dist:
                            min_dist = dist
                            target = monster
                    if target:
                        died = target.take_damage(tower.damage * 25)
                        if died:
                            money += target.reward
                        tower.last_shot_time = current_time / 1000
                        
                        laser_color = Yellow
                        if tower.level == 2: laser_color = Cyan
                        elif tower.level == 3: laser_color = Gold
                        elif tower.level >= 4: laser_color = Red
                        pygame.draw.line(screen, laser_color, (tower.center_x, tower.center_y), (target.x, target.y), 2 + tower.level)
                        pygame.display.update()

            monsters = [m for m in monsters if m.alive]

        draw(screen, grid, Rows, width, HEIGHT, monsters, towers, money, base_health, current_algo, difficulty, max_base_health, algo_timer)

        if game_over:
            text = LARGE_FONT.render("GAME OVER", 1, Red)
            screen.blit(text, (WIDTH // 2 - 100, WIDTH // 2))
            pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main(screen, WIDTH)
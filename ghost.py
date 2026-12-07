import math
import pygame
from config import WIDTH, HEIGHT

# Hướng di chuyển: (dx, dy) tương ứng với (0: RIGHT, 1: LEFT, 2: UP, 3: DOWN)
DIR_OFFSETS = {
    0: (1, 0),
    1: (-1, 0),
    2: (0, -1),
    3: (0, 1)
}

# Hướng quay đầu ngược lại (180 độ)
OPPOSITE_DIR = {
    0: 1,  # Phải -> Trái
    1: 0,  # Trái -> Phải
    2: 3,  # Lên -> Xuống
    3: 2   # Xuống -> Lên
}


class Ghost:
    def __init__(self, x_coord, y_coord, target, speed, img, direct, dead, box, id, spooked_img, dead_img, white_spooked_img=None):
        self.x_pos = x_coord
        self.y_pos = y_coord
        self.center_x = int(self.x_pos + 22)
        self.center_y = int(self.y_pos + 22)
        self.target = target
        self.speed = speed
        self.img = img
        self.direction = direct
        self.dead = dead
        self.in_box = box
        self.id = id
        self.spooked_img = spooked_img
        self.dead_img = dead_img
        self.white_spooked_img = white_spooked_img
        self.turns = [False, False, False, False]
        self.rect = None

    def draw(self, screen, powerup, eaten_ghost, flash_white=False):
        """Vẽ ghost với hình ảnh tương ứng theo trạng thái"""
        if (not powerup and not self.dead) or (eaten_ghost[self.id] and powerup and not self.dead):
            screen.blit(self.img, (self.x_pos, self.y_pos))
        elif powerup and not self.dead and not eaten_ghost[self.id]:
            if flash_white and self.white_spooked_img is not None:
                screen.blit(self.white_spooked_img, (self.x_pos, self.y_pos))
            else:
                screen.blit(self.spooked_img, (self.x_pos, self.y_pos))
        else:
            screen.blit(self.dead_img, (self.x_pos, self.y_pos))
        
        ghost_rect = pygame.rect.Rect((self.center_x - 18, self.center_y - 18), (36, 36))
        self.rect = ghost_rect
        return ghost_rect

    def check_collisions(self, level):
        """Kiểm tra địa hình xung quanh và cập nhật các hướng có thể đi [phải, trái, lên, xuống]"""
        num1 = (HEIGHT - 50) // 32
        num2 = WIDTH // 30
        num3 = 15
        self.turns = [False, False, False, False]
        
        # Cập nhật center_x, center_y chính xác mỗi frame
        self.center_x = int(self.x_pos + 22)
        self.center_y = int(self.y_pos + 22)
        
        if 0 < self.center_x // 30 < 29:
            if level[(self.center_y - num3) // num1][self.center_x // num2] == 9:
                self.turns[2] = True
                
            if level[self.center_y // num1][(self.center_x - num3) // num2] < 3 \
                    or (level[self.center_y // num1][(self.center_x - num3) // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[1] = True
                
            if level[self.center_y // num1][(self.center_x + num3) // num2] < 3 \
                    or (level[self.center_y // num1][(self.center_x + num3) // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[0] = True
                
            if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                    or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[3] = True
                
            if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                    or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[2] = True

            if self.direction == 2 or self.direction == 3:
                if 12 <= self.center_x % num2 <= 18:
                    if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[3] = True
                    if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[2] = True
                if 12 <= self.center_y % num1 <= 18:
                    if level[self.center_y // num1][(self.center_x - num2) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x - num2) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[1] = True
                    if level[self.center_y // num1][(self.center_x + num2) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x + num2) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[0] = True

            if self.direction == 0 or self.direction == 1:
                if 12 <= self.center_x % num2 <= 18:
                    if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[3] = True
                    if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[2] = True
                if 12 <= self.center_y % num1 <= 18:
                    if level[self.center_y // num1][(self.center_x - num3) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x - num3) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[1] = True
                    if level[self.center_y // num1][(self.center_x + num3) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x + num3) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[0] = True
        else:
            self.turns[0] = True
            self.turns[1] = True
            
        if 350 < self.x_pos < 550 and 370 < self.y_pos < 480:
            self.in_box = True
        else:
            self.in_box = False
            
        return self.turns, self.in_box

    def move_towards_target(self):

        target_x, target_y = self.target
        best_dir = self.direction
        min_dist = float('inf')
        opposite = OPPOSITE_DIR.get(self.direction, -1)

        # 1. Tìm danh sách các hướng đi hợp lệ (không gặp tường và không quay đằng sau lưng)
        valid_dirs = [d for d in range(4) if self.turns[d] and d != opposite]

        # 2. Nếu đi vào đường cụt (không có hướng nào hợp lệ trừ quay đầu), bắt buộc phải quay đầu
        if not valid_dirs and self.turns[opposite]:
            valid_dirs = [opposite]

        # 3. Thứ tự ưu tiên bẻ lái khi khoảng cách bằng nhau: UP (2), LEFT (1), DOWN (3), RIGHT (0)
        priority_order = [2, 1, 3, 0]
        sorted_dirs = [d for d in priority_order if d in valid_dirs]

        # 4. Tính khoảng cách đến Target cho từng hướng và chọn hướng ngắn nhất
        for d in sorted_dirs:
            dx, dy = DIR_OFFSETS[d]
            next_x = self.x_pos + dx * self.speed
            next_y = self.y_pos + dy * self.speed
            dist = math.hypot(next_x - target_x, next_y - target_y)

            if dist < min_dist:
                min_dist = dist
                best_dir = d

        # 5. Cập nhật hướng và vị trí
        self.direction = best_dir
        dx, dy = DIR_OFFSETS[self.direction]
        self.x_pos += dx * self.speed
        self.y_pos += dy * self.speed

        # 6. Xử lý đường hầm Teleport hông màn hình
        if self.x_pos < -30:
            self.x_pos = 900
        elif self.x_pos > 900:
            self.x_pos = -30

        return self.x_pos, self.y_pos, self.direction

    def move_blinky(self):
        return self.move_towards_target()

    def move_inky(self):
        return self.move_towards_target()

    def move_pinky(self):
        return self.move_towards_target()

    def move_clyde(self):
        return self.move_towards_target()
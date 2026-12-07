import pygame
from config import WIDTH, HEIGHT, COLOR, PI

# Cache surface chứa tường tĩnh để tối ưu hóa hiệu năng render
_walls_surface = None
_last_level_id = None

def draw_board(screen, level, flicker):
    """Vẽ bản đồ game (đã tối ưu hóa bằng cách cache tường tĩnh)"""
    global _walls_surface, _last_level_id
    
    num1 = (HEIGHT - 50) // 32
    num2 = WIDTH // 30
    
    # Tạo lại cache nếu đổi level hoặc chưa khởi tạo
    current_level_id = id(level)
    if _walls_surface is None or _last_level_id != current_level_id:
        _last_level_id = current_level_id
        # Tạo surface màu đen chứa các tường tĩnh
        _walls_surface = pygame.Surface((WIDTH, HEIGHT))
        _walls_surface.fill('black')
        
        for i in range(len(level)):
            for j in range(len(level[i])):
                val = level[i][j]
                if val == 3:
                    # Vẽ đường dọc
                    pygame.draw.line(_walls_surface, COLOR, 
                        (j * num2 + (0.5 * num2), i * num1),
                        (j * num2 + (0.5 * num2), i * num1 + num1), 3)
                elif val == 4:
                    # Vẽ đường ngang
                    pygame.draw.line(_walls_surface, COLOR, 
                        (j * num2, i * num1 + (0.5 * num1)),
                        (j * num2 + num2, i * num1 + (0.5 * num1)), 3)
                elif val == 5:
                    # Vẽ góc dưới phải
                    pygame.draw.arc(_walls_surface, COLOR, 
                        [(j * num2 - (num2 * 0.4)) - 2, (i * num1 + (0.5 * num1)), num2, num1],
                        0, PI / 2, 3)
                elif val == 6:
                    # Vẽ góc dưới trái
                    pygame.draw.arc(_walls_surface, COLOR,
                        [(j * num2 + (num2 * 0.5)), (i * num1 + (0.5 * num1)), num2, num1], 
                        PI / 2, PI, 3)
                elif val == 7:
                    # Vẽ góc trên trái
                    pygame.draw.arc(_walls_surface, COLOR, 
                        [(j * num2 + (num2 * 0.5)), (i * num1 - (0.4 * num1)), num2, num1], 
                        PI, 3 * PI / 2, 3)
                elif val == 8:
                    # Vẽ góc trên phải
                    pygame.draw.arc(_walls_surface, COLOR,
                        [(j * num2 - (num2 * 0.4)) - 2, (i * num1 - (0.4 * num1)), num2, num1], 
                        3 * PI / 2, 2 * PI, 3)
                elif val == 9:
                    # Vẽ cổng ghost
                    pygame.draw.line(_walls_surface, 'white', 
                        (j * num2, i * num1 + (0.5 * num1)),
                        (j * num2 + num2, i * num1 + (0.5 * num1)), 3)

    # Vẽ toàn bộ tường từ cache
    screen.blit(_walls_surface, (0, 0))
    
    # Vẽ các chấm nhỏ (1) và power pellet (2) động
    for i in range(len(level)):
        for j in range(len(level[i])):
            val = level[i][j]
            if val == 1:
                # Vẽ chấm nhỏ
                pygame.draw.circle(screen, 'white', 
                    (j * num2 + (0.5 * num2), i * num1 + (0.5 * num1)), 4)
            elif val == 2 and not flicker:
                # Vẽ power pellet
                pygame.draw.circle(screen, 'white', 
                    (j * num2 + (0.5 * num2), i * num1 + (0.5 * num1)), 10)
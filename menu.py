import pygame
import math
from config import WIDTH, HEIGHT

def draw_menu(screen, high_score, frame_counter):
    """Vẽ màn hình menu chính với giao diện đẹp"""
    # === NỀN GRADIENT ===
    for y in range(HEIGHT):
        # Gradient từ xanh đậm (trên) sang đen (dưới)
        ratio = y / HEIGHT
        r = int(0 * (1 - ratio))
        g = int(10 * (1 - ratio))
        b = int(40 * (1 - ratio) + 5)
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))

    # === TIÊU ĐỀ PAC-MAN ===
    title_font = pygame.font.Font('freesansbold.ttf', 80)
    
    # Shadow
    shadow_text = title_font.render('PAC-MAN', True, (80, 60, 0))
    shadow_rect = shadow_text.get_rect(center=(WIDTH // 2 + 3, 153))
    screen.blit(shadow_text, shadow_rect)
    
    # Glow effect
    glow_intensity = int(40 + 20 * math.sin(frame_counter * 0.05))
    glow_text = title_font.render('PAC-MAN', True, (255, 255, glow_intensity))
    glow_rect = glow_text.get_rect(center=(WIDTH // 2, 150))
    screen.blit(glow_text, glow_rect)
    
    # === SUBTITLE ===
    sub_font = pygame.font.Font('freesansbold.ttf', 20)
    sub_text = sub_font.render('~ Python Edition ~', True, (100, 130, 255))
    sub_rect = sub_text.get_rect(center=(WIDTH // 2, 210))
    screen.blit(sub_text, sub_rect)

    # === ĐƯỜNG KẺ TRANG TRÍ ===
    line_y = 245
    line_width = 400
    line_x = (WIDTH - line_width) // 2
    for i in range(line_width):
        progress = i / line_width
        alpha = int(255 * (1 - abs(progress - 0.5) * 2))
        color = (alpha // 3, alpha // 3, alpha)
        pygame.draw.line(screen, color, (line_x + i, line_y), (line_x + i, line_y + 1))

    # === HIGH SCORE ===
    if high_score > 0:
        hs_font = pygame.font.Font('freesansbold.ttf', 22)
        hs_text = hs_font.render(f'HIGH SCORE', True, (180, 100, 100))
        hs_rect = hs_text.get_rect(center=(WIDTH // 2, 280))
        screen.blit(hs_text, hs_rect)
        
        hs_val_font = pygame.font.Font('freesansbold.ttf', 36)
        hs_val = hs_val_font.render(f'{high_score}', True, (255, 200, 50))
        hs_val_rect = hs_val.get_rect(center=(WIDTH // 2, 315))
        screen.blit(hs_val, hs_val_rect)

    # === ANIMATED PAC-MAN EATING DOTS ===
    _draw_pacman_animation(screen, frame_counter)

    # === "PRESS SPACE TO START" PULSING ===
    pulse = abs(math.sin(frame_counter * 0.04))
    alpha_val = int(100 + 155 * pulse)
    start_font = pygame.font.Font('freesansbold.ttf', 28)
    start_color = (alpha_val, alpha_val, alpha_val)
    start_text = start_font.render('Press SPACE to Start', True, start_color)
    start_rect = start_text.get_rect(center=(WIDTH // 2, 460))
    screen.blit(start_text, start_rect)

    # === BẢNG HƯỚNG DẪN ĐIỀU KHIỂN ===
    _draw_controls_panel(screen, frame_counter)

    # === CREDIT ===
    credit_font = pygame.font.Font('freesansbold.ttf', 12)
    credit_text = credit_font.render('Made with Pygame', True, (50, 50, 70))
    credit_rect = credit_text.get_rect(center=(WIDTH // 2, HEIGHT - 20))
    screen.blit(credit_text, credit_rect)


def _draw_pacman_animation(screen, frame_counter):
    """Vẽ animation Pac-Man ăn chấm chạy qua màn hình"""
    pac_y = 390
    speed = 3
    cycle_length = WIDTH + 100
    pac_x = (frame_counter * speed) % cycle_length - 50
    
    # Vẽ các chấm phía trước Pac-Man
    for dot_x in range(130, 780, 35):
        if dot_x > pac_x + 20:
            pygame.draw.circle(screen, (255, 255, 200), (dot_x, pac_y), 4)
    
    # Vẽ Pac-Man (vòng tròn vàng với miệng há)
    mouth_angle = abs(math.sin(frame_counter * 0.3)) * 45
    if mouth_angle < 5:
        mouth_angle = 5
    
    start_angle = math.radians(mouth_angle)
    end_angle = math.radians(360 - mouth_angle)
    
    pygame.draw.circle(screen, (255, 220, 0), (int(pac_x), pac_y), 18)
    # Cắt miệng bằng tam giác đen
    if mouth_angle > 5:
        mouth_len = 22
        top_point = (int(pac_x) + int(mouth_len * math.cos(math.radians(mouth_angle))),
                     pac_y - int(mouth_len * math.sin(math.radians(mouth_angle))))
        bot_point = (int(pac_x) + int(mouth_len * math.cos(math.radians(-mouth_angle))),
                     pac_y + int(mouth_len * math.sin(math.radians(mouth_angle))))
        
        # Lấy màu nền tại vị trí đó (đen hoặc gradient tối)
        bg_color = (0, int(10 * (1 - pac_y / HEIGHT)), int(40 * (1 - pac_y / HEIGHT) + 5))
        pygame.draw.polygon(screen, bg_color, [(int(pac_x), pac_y), top_point, bot_point])


def _draw_controls_panel(screen, frame_counter):
    """Vẽ bảng hướng dẫn điều khiển đẹp"""
    panel_x = 170
    panel_y = 530
    panel_w = 560
    panel_h = 300
    
    # Nền panel với viền bo tròn
    # Border glow
    border_color = (30, 50, 100)
    pygame.draw.rect(screen, border_color, 
                     [panel_x - 2, panel_y - 2, panel_w + 4, panel_h + 4], 0, 15)
    # Panel background
    panel_surface = pygame.Surface((panel_w, panel_h))
    panel_surface.fill((10, 12, 30))
    panel_surface.set_alpha(220)
    screen.blit(panel_surface, (panel_x, panel_y))
    # Bo tròn border
    pygame.draw.rect(screen, (40, 60, 120), 
                     [panel_x, panel_y, panel_w, panel_h], 2, 15)
    
    # Tiêu đề "CONTROLS"
    ctrl_title_font = pygame.font.Font('freesansbold.ttf', 18)
    ctrl_title = ctrl_title_font.render('CONTROLS', True, (0, 200, 220))
    ctrl_rect = ctrl_title.get_rect(center=(WIDTH // 2, panel_y + 25))
    screen.blit(ctrl_title, ctrl_rect)
    
    # Đường kẻ ngang dưới tiêu đề
    line_start = panel_x + 40
    line_end = panel_x + panel_w - 40
    pygame.draw.line(screen, (40, 60, 120), (line_start, panel_y + 42), (line_end, panel_y + 42), 1)
    
    # === VẼ CÁC PHÍM MŨI TÊN ===
    arrows_center_x = WIDTH // 2 - 100
    arrows_center_y = panel_y + 105
    key_size = 36
    key_gap = 4
    
    _draw_arrow_keys(screen, arrows_center_x, arrows_center_y, key_size, key_gap)
    
    # Label "Move"
    label_font = pygame.font.Font('freesansbold.ttf', 16)
    move_label = label_font.render('Move', True, (180, 180, 200))
    screen.blit(move_label, (arrows_center_x + key_size + 55, arrows_center_y - 5))
    
    # === SPACE BAR ===
    space_y = panel_y + 180
    space_x = WIDTH // 2 - 160
    _draw_key_box(screen, space_x, space_y, 140, 32, 'SPACE')
    
    space_label_font = pygame.font.Font('freesansbold.ttf', 14)
    space_desc = space_label_font.render('Start / Pause / Resume', True, (160, 160, 180))
    screen.blit(space_desc, (space_x + 160, space_y + 8))
    
    # === ESC KEY ===
    esc_y = panel_y + 230
    esc_x = WIDTH // 2 - 160
    _draw_key_box(screen, esc_x, esc_y, 60, 32, 'ESC')
    
    esc_desc = space_label_font.render('Quit / Back to Menu', True, (160, 160, 180))
    screen.blit(esc_desc, (esc_x + 160, esc_y + 8))


def _draw_arrow_keys(screen, cx, cy, size, gap):
    """Vẽ nhóm 4 phím mũi tên kiểu bàn phím"""
    half = size // 2
    
    # Phím UP (trên giữa)
    up_x = cx
    up_y = cy - half - gap
    _draw_key_box(screen, up_x - half, up_y - half, size, size, None)
    _draw_arrow_icon(screen, up_x, up_y, 'up')
    
    # Phím DOWN (dưới giữa)
    dn_x = cx
    dn_y = cy + half + gap
    _draw_key_box(screen, dn_x - half, dn_y - half, size, size, None)
    _draw_arrow_icon(screen, dn_x, dn_y, 'down')
    
    # Phím LEFT (trái dưới)
    lt_x = cx - size - gap
    lt_y = cy + half + gap
    _draw_key_box(screen, lt_x - half, lt_y - half, size, size, None)
    _draw_arrow_icon(screen, lt_x, lt_y, 'left')
    
    # Phím RIGHT (phải dưới)
    rt_x = cx + size + gap
    rt_y = cy + half + gap
    _draw_key_box(screen, rt_x - half, rt_y - half, size, size, None)
    _draw_arrow_icon(screen, rt_x, rt_y, 'right')


def _draw_key_box(screen, x, y, w, h, label):
    """Vẽ một phím bàn phím với hiệu ứng 3D"""
    # Bóng đổ
    pygame.draw.rect(screen, (15, 15, 35), [x + 2, y + 2, w, h], 0, 6)
    # Nền phím
    pygame.draw.rect(screen, (35, 40, 65), [x, y, w, h], 0, 6)
    # Highlight trên
    pygame.draw.rect(screen, (55, 65, 100), [x + 1, y + 1, w - 2, h // 2], 0, 6)
    # Viền
    pygame.draw.rect(screen, (70, 80, 130), [x, y, w, h], 1, 6)
    
    # Label text
    if label:
        key_font = pygame.font.Font('freesansbold.ttf', 13)
        key_text = key_font.render(label, True, (200, 210, 240))
        key_rect = key_text.get_rect(center=(x + w // 2, y + h // 2 + 1))
        screen.blit(key_text, key_rect)


def _draw_arrow_icon(screen, cx, cy, direction):
    """Vẽ biểu tượng mũi tên trong phím"""
    arrow_color = (180, 200, 255)
    size = 8
    
    if direction == 'up':
        points = [(cx, cy - size), (cx - size, cy + size // 2), (cx + size, cy + size // 2)]
    elif direction == 'down':
        points = [(cx, cy + size), (cx - size, cy - size // 2), (cx + size, cy - size // 2)]
    elif direction == 'left':
        points = [(cx - size, cy), (cx + size // 2, cy - size), (cx + size // 2, cy + size)]
    elif direction == 'right':
        points = [(cx + size, cy), (cx - size // 2, cy - size), (cx - size // 2, cy + size)]
    
    pygame.draw.polygon(screen, arrow_color, points)

import math

DIR_OFFSETS = ((1, 0), (-1, 0), (0, -1), (0, 1))

RETURN_TARGET = (380, 400) 
EXIT_BOX_TARGET = (400, 100)  


def is_in_box(x, y):
    return 340 < x < 560 and 340 < y < 500


def get_ahead_point(x, y, direction, distance):
    if 0 <= direction <= 3:
        dx, dy = DIR_OFFSETS[direction]
        return (x + dx * distance, y + dy * distance)
    return (x, y)


def clamp_target(target):
    """Giới hạn tọa độ mục tiêu nằm gọn trong khung bản đồ"""
    return (max(50, min(850, target[0])), max(50, min(900, target[1])))


def get_targets(player_x, player_y, blink_x, blink_y, ink_x, ink_y, 
                pink_x, pink_y, clyd_x, clyd_y, powerup, 
                blinky_dead, inky_dead, pinky_dead, clyde_dead, eaten_ghost,
                player_direction):
    
    # 1. Xác định góc trốn xa Pac-Man nhất khi Powerup
    runaway_x = 900 if player_x < 450 else 0
    runaway_y = 900 if player_y < 450 else 0
    
    # 2. XỬ LÝ CHẾ ĐỘ POWERUP (SỢ HÃI / CHẠY TRỐN)
    if powerup:
        # Blinky
        if blinky_dead:
            blink_target = RETURN_TARGET
        elif eaten_ghost[0]:
            blink_target = EXIT_BOX_TARGET if is_in_box(blink_x, blink_y) else (player_x, player_y)
        else:
            blink_target = (runaway_x, runaway_y)
            
        # Inky
        if inky_dead:
            ink_target = RETURN_TARGET
        elif eaten_ghost[1]:
            ink_target = EXIT_BOX_TARGET if is_in_box(ink_x, ink_y) else (player_x, player_y)
        else:
            ink_target = (runaway_x, player_y)
            
        # Pinky
        if pinky_dead:
            pink_target = RETURN_TARGET
        elif eaten_ghost[2]:
            pink_target = EXIT_BOX_TARGET if is_in_box(pink_x, pink_y) else (player_x, player_y)
        else:
            pink_target = (player_x, runaway_y)
            
        # Clyde
        if clyde_dead:
            clyd_target = RETURN_TARGET
        elif eaten_ghost[3]:
            clyd_target = EXIT_BOX_TARGET if is_in_box(clyd_x, clyd_y) else (player_x, player_y)
        else:
            clyd_target = (450, 450)
            
        return [blink_target, ink_target, pink_target, clyd_target]

    # 3. XỬ LÝ CHẾ ĐỘ SĂN ĐUỔI BÌNH THƯỜNG (CHASE MODE)
    
    # --- Blinky (Đỏ) - Đuổi trực tiếp ---
    if blinky_dead:
        blink_target = RETURN_TARGET
    elif is_in_box(blink_x, blink_y):
        blink_target = EXIT_BOX_TARGET
    else:
        blink_target = (player_x, player_y)
        
    # --- Pinky (Hồng) - Đón đầu 4 ô ---
    if pinky_dead:
        pink_target = RETURN_TARGET
    elif is_in_box(pink_x, pink_y):
        pink_target = EXIT_BOX_TARGET
    else:
        pink_target = clamp_target(get_ahead_point(player_x, player_y, player_direction, 120))
        
    # --- Inky (Xanh) - Dự đoán theo khoảng cách linh hoạt (Dynamic Lead Time) ---
    if inky_dead:
        ink_target = RETURN_TARGET
    elif is_in_box(ink_x, ink_y):
        ink_target = EXIT_BOX_TARGET
    else:
        # Tính khoảng cách Euclid từ Inky đến Pac-Man
        dist_to_player = math.hypot(ink_x - player_x, ink_y - player_y)
        # Khoảng cách đón đầu tỉ lệ thuận với khoảng cách (hệ số K = 0.6)
        lead_distance = dist_to_player * 0.6
        # Giới hạn khoảng cách đón đầu tối thiểu 60px (2 ô) và tối đa 300px (10 ô)
        lead_distance = max(60, min(300, lead_distance))
        # Tính điểm đón đầu phía trước Pac-Man theo hướng đi
        ink_target = clamp_target(get_ahead_point(player_x, player_y, player_direction, lead_distance))
        
    # --- Clyde (Cam) - Dựa trên khoảng cách ---
    if clyde_dead:
        clyd_target = RETURN_TARGET
    elif is_in_box(clyd_x, clyd_y):
        clyd_target = EXIT_BOX_TARGET
    else:
        dist_to_player = math.hypot(clyd_x - player_x, clyd_y - player_y)
        if dist_to_player > 240:
            clyd_target = (player_x, player_y)
        else:
            clyd_target = (50, 900)
            
    return [blink_target, ink_target, pink_target, clyd_target]

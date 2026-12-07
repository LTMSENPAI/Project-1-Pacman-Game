import pygame
from config import FONT, MAX_LEVEL

def draw_ui(screen, game_state, player_images):
    """Vẽ giao diện người dùng (điểm, mạng, level, thông báo)"""
    # Hiển thị điểm
    score_text = FONT.render(f'Score: {game_state.score}', True, 'white')
    screen.blit(score_text, (10, 920))
    
    # Hiển thị level
    level_text = FONT.render(f'Level: {game_state.current_level}', True, 'cyan')
    screen.blit(level_text, (300, 920))
    
    # Hiển thị powerup indicator
    if game_state.powerup:
        pygame.draw.circle(screen, 'blue', (500, 930), 15)
    
    # Hiển thị số mạng
    for i in range(game_state.lives):
        screen.blit(pygame.transform.scale(player_images[0], (30, 30)), 
                   (650 + i * 40, 915))
    
    # Hiển thị "READY!" khi đang startup
    from config import STARTUP_TIME
    if game_state.startup_counter < STARTUP_TIME and not game_state.game_over and not game_state.game_won and not game_state.level_complete:
        ready_font = pygame.font.Font('freesansbold.ttf', 40)
        ready_text = ready_font.render('READY!', True, 'yellow')
        text_rect = ready_text.get_rect(center=(450, 540))
        screen.blit(ready_text, text_rect)
        
    # Hiển thị "PAUSED" khi đang tạm dừng
    if game_state.paused:
        pygame.draw.rect(screen, 'white', [300, 500, 300, 80], 0, 10)
        pygame.draw.rect(screen, 'dark gray', [310, 510, 280, 60], 0, 10)
        paused_font = pygame.font.Font('freesansbold.ttf', 40)
        paused_text = paused_font.render('PAUSED', True, 'yellow')
        text_rect = paused_text.get_rect(center=(450, 540))
        screen.blit(paused_text, text_rect)
    
    # Hiển thị game over
    if game_state.game_over:
        _draw_overlay(screen, game_state, 'GAME OVER', 'red')
    
    # Hiển thị level complete (chưa phải level cuối)
    if game_state.level_complete and not game_state.game_won:
        _draw_overlay_level_complete(screen, game_state)
    
    # Hiển thị thắng game (level cuối)
    if game_state.game_won:
        _draw_overlay(screen, game_state, 'VICTORY!', 'green')

def _draw_overlay(screen, game_state, title, color):
    """Vẽ overlay game over hoặc victory"""
    pygame.draw.rect(screen, 'white', [50, 200, 800, 300], 0, 10)
    pygame.draw.rect(screen, 'dark gray', [70, 220, 760, 260], 0, 10)
    
    big_font = pygame.font.Font('freesansbold.ttf', 60)
    small_font = pygame.font.Font('freesansbold.ttf', 30)
    
    # Dòng 1: Tiêu đề
    title_text = big_font.render(title, True, color)
    text_rect = title_text.get_rect(center=(450, 280))
    screen.blit(title_text, text_rect)
    
    # Dòng 2: Score
    score_display = small_font.render(f'Final Score: {game_state.score}', True, 'white')
    score_rect = score_display.get_rect(center=(450, 350))
    screen.blit(score_display, score_rect)
    
    # Dòng 3: Restart
    restart_text = small_font.render('Press SPACE to restart', True, 'yellow')
    restart_rect = restart_text.get_rect(center=(450, 400))
    screen.blit(restart_text, restart_rect)

def _draw_overlay_level_complete(screen, game_state):
    """Vẽ overlay khi hoàn thành level"""
    pygame.draw.rect(screen, 'white', [50, 200, 800, 300], 0, 10)
    pygame.draw.rect(screen, 'dark gray', [70, 220, 760, 260], 0, 10)
    
    big_font = pygame.font.Font('freesansbold.ttf', 50)
    small_font = pygame.font.Font('freesansbold.ttf', 30)
    
    # Dòng 1: Level Complete
    title = big_font.render(f'Level {game_state.current_level} Complete!', True, 'cyan')
    text_rect = title.get_rect(center=(450, 280))
    screen.blit(title, text_rect)
    
    # Dòng 2: Score
    score_display = small_font.render(f'Score: {game_state.score}', True, 'white')
    score_rect = score_display.get_rect(center=(450, 350))
    screen.blit(score_display, score_rect)
    
    # Dòng 3: Next level
    next_text = small_font.render('Press SPACE for next level', True, 'yellow')
    next_rect = next_text.get_rect(center=(450, 400))
    screen.blit(next_text, next_rect)
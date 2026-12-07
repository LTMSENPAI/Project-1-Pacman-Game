import pygame
from config import WIDTH, HEIGHT, FPS, PLAYER_SPEED, POWERUP_DURATION, STARTUP_TIME, MAX_LEVEL
from assets import load_assets
from map import draw_board
from player import draw_player, check_position, move_player, check_collisions
from ghost import Ghost
from game_state import GameState
from ghost_ai import get_targets
from collision import check_ghost_collisions, revive_ghosts
from ui import draw_ui
from menu import draw_menu
from sounds import create_sounds

def main():
    # Khởi tạo pygame
    pygame.display.set_caption('Pac-Man')
    screen = pygame.display.set_mode([WIDTH, HEIGHT])
    timer = pygame.time.Clock()
    
    # Load assets và âm thanh
    assets = load_assets()
    sounds = create_sounds()
    
    # Tạo game state
    game_state = GameState()
    
    # Trạng thái game: 'menu', 'playing', 'game_over', 'level_complete', 'game_won'
    game_mode = 'menu'
    menu_counter = 0
    
    # Biến theo dõi level transition
    level_transition_timer = 0
    
    # Game loop
    run = True
    while run:
        timer.tick(FPS)
        
        # === CHẾ ĐỘ MENU ===
        if game_mode == 'menu':
            menu_counter += 1
            draw_menu(screen, game_state.high_score, menu_counter)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        game_state.reset()
                        game_mode = 'playing'
                        sounds['menu_select'].play()
                        sounds['ready'].play()
                    if event.key == pygame.K_ESCAPE:
                        run = False
            
            pygame.display.flip()
            continue
        
        # === CHẾ ĐỘ CHƠI ===
        if game_state.paused:
            screen.fill('black')
            draw_board(screen, game_state.level, game_state.flicker)
            center_x = game_state.player_x + 23
            center_y = game_state.player_y + 24
            
            # Vẽ player
            pygame.draw.circle(screen, 'black', (center_x, center_y), 20, 2)
            draw_player(screen, assets['player'], game_state.player_x, 
                       game_state.player_y, game_state.direction, game_state.counter)
            
            # Tạo ghost objects tĩnh
            blinky = Ghost(game_state.blinky_x, game_state.blinky_y, game_state.targets[0], 
                          0, assets['blinky'], game_state.blinky_direction, 
                          game_state.blinky_dead, game_state.blinky_box, 0, 
                          assets['spooked'], assets['dead'], assets['white_spooked'])
            inky = Ghost(game_state.inky_x, game_state.inky_y, game_state.targets[1], 
                        0, assets['inky'], game_state.inky_direction, 
                        game_state.inky_dead, game_state.inky_box, 1, 
                        assets['spooked'], assets['dead'], assets['white_spooked'])
            pinky = Ghost(game_state.pinky_x, game_state.pinky_y, game_state.targets[2], 
                         0, assets['pinky'], game_state.pinky_direction, 
                         game_state.pinky_dead, game_state.pinky_box, 2, 
                         assets['spooked'], assets['dead'], assets['white_spooked'])
            clyde = Ghost(game_state.clyde_x, game_state.clyde_y, game_state.targets[3], 
                         0, assets['clyde'], game_state.clyde_direction, 
                         game_state.clyde_dead, game_state.clyde_box, 3, 
                         assets['spooked'], assets['dead'], assets['white_spooked'])
            
            # Vẽ ghosts
            blinky.draw(screen, game_state.powerup, game_state.eaten_ghost)
            inky.draw(screen, game_state.powerup, game_state.eaten_ghost)
            pinky.draw(screen, game_state.powerup, game_state.eaten_ghost)
            clyde.draw(screen, game_state.powerup, game_state.eaten_ghost)
            
            # Vẽ UI
            draw_ui(screen, game_state, assets['player'])
            
            # Xử lý sự kiện lúc tạm dừng
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        game_state.update_high_score()
                        game_mode = 'menu'
                        game_state.paused = False
                    if event.key == pygame.K_SPACE:
                        game_state.paused = False
                        sounds['menu_select'].play()
            
            pygame.display.flip()
            continue

        # Cập nhật counter và flicker
        if game_state.counter < 19:
            game_state.counter += 1
            if game_state.counter > 3:
                game_state.flicker = False
        else:
            game_state.counter = 0
            game_state.flicker = True
        
        # Cập nhật powerup
        if game_state.powerup and game_state.power_counter < POWERUP_DURATION:
            game_state.power_counter += 1
        elif game_state.powerup and game_state.power_counter >= POWERUP_DURATION:
            game_state.power_counter = 0
            game_state.powerup = False
            game_state.eaten_ghost = [False, False, False, False]
        
        # Startup counter
        if game_state.startup_counter < STARTUP_TIME and not game_state.game_over \
                and not game_state.game_won and not game_state.level_complete:
            game_state.moving = False
            game_state.startup_counter += 1
        else:
            game_state.moving = True
        
        # Vẽ màn hình
        screen.fill('black')
        draw_board(screen, game_state.level, game_state.flicker)
        
        # Tính center
        center_x = game_state.player_x + 23
        center_y = game_state.player_y + 24
        
        # Cập nhật tốc độ ghost
        game_state.update_ghost_speeds()
        
        # Kiểm tra thắng level
        if game_state.check_win() and not game_state.level_complete and not game_state.game_won:
            if game_state.current_level >= MAX_LEVEL:
                # Thắng game hoàn toàn
                game_state.game_won = True
                game_state.moving = False
                game_state.update_high_score()
                sounds['win_game'].play()
            else:
                # Hoàn thành level, chưa phải level cuối
                game_state.level_complete = True
                game_state.moving = False
                game_state.update_high_score()
                sounds['victory'].play()
        
        # Vẽ player
        player_circle = pygame.draw.circle(screen, 'black', (center_x, center_y), 20, 2)
        draw_player(screen, assets['player'], game_state.player_x, 
                   game_state.player_y, game_state.direction, game_state.counter)
        
        # Xác định xem ghost có nhấp nháy trắng không (ở 2 giây cuối của powerup)
        # 2 giây tương đương với 120 frames (FPS=60)
        flash_white = False
        if game_state.powerup and (POWERUP_DURATION - game_state.power_counter) < 120:
            if (game_state.power_counter // 15) % 2 == 0:
                flash_white = True

        # Tạo ghost objects
        blinky = Ghost(game_state.blinky_x, game_state.blinky_y, game_state.targets[0], 
                      game_state.ghost_speeds[0], assets['blinky'], game_state.blinky_direction, 
                      game_state.blinky_dead, game_state.blinky_box, 0, 
                      assets['spooked'], assets['dead'], assets['white_spooked'])
        
        inky = Ghost(game_state.inky_x, game_state.inky_y, game_state.targets[1], 
                    game_state.ghost_speeds[1], assets['inky'], game_state.inky_direction, 
                    game_state.inky_dead, game_state.inky_box, 1, 
                    assets['spooked'], assets['dead'], assets['white_spooked'])
        
        pinky = Ghost(game_state.pinky_x, game_state.pinky_y, game_state.targets[2], 
                     game_state.ghost_speeds[2], assets['pinky'], game_state.pinky_direction, 
                     game_state.pinky_dead, game_state.pinky_box, 2, 
                     assets['spooked'], assets['dead'], assets['white_spooked'])
        
        clyde = Ghost(game_state.clyde_x, game_state.clyde_y, game_state.targets[3], 
                     game_state.ghost_speeds[3], assets['clyde'], game_state.clyde_direction, 
                     game_state.clyde_dead, game_state.clyde_box, 3, 
                     assets['spooked'], assets['dead'], assets['white_spooked'])
        
        # Vẽ ghosts
        blinky.check_collisions(game_state.level)
        blinky.draw(screen, game_state.powerup, game_state.eaten_ghost, flash_white)
        
        inky.check_collisions(game_state.level)
        inky.draw(screen, game_state.powerup, game_state.eaten_ghost, flash_white)
        
        pinky.check_collisions(game_state.level)
        pinky.draw(screen, game_state.powerup, game_state.eaten_ghost, flash_white)
        
        clyde.check_collisions(game_state.level)
        clyde.draw(screen, game_state.powerup, game_state.eaten_ghost, flash_white)
        
        # Vẽ UI (dùng game_state trực tiếp)
        draw_ui(screen, game_state, assets['player'])
        
        # Cập nhật targets
        game_state.targets = get_targets(
            game_state.player_x, game_state.player_y,
            game_state.blinky_x, game_state.blinky_y,
            game_state.inky_x, game_state.inky_y,
            game_state.pinky_x, game_state.pinky_y,
            game_state.clyde_x, game_state.clyde_y,
            game_state.powerup,
            game_state.blinky_dead, game_state.inky_dead, 
            game_state.pinky_dead, game_state.clyde_dead,
            game_state.eaten_ghost,
            game_state.direction
        )
        
        # Kiểm tra hướng có thể đi
        game_state.turns_allowed = check_position(center_x, center_y, 
                                                  game_state.level, game_state.direction)
        
        # Di chuyển
        if game_state.moving and not game_state.level_complete:
            game_state.player_x, game_state.player_y = move_player(
                game_state.player_x, game_state.player_y, 
                game_state.direction, game_state.turns_allowed, PLAYER_SPEED)
            
            # Di chuyển ghosts
            if not game_state.blinky_dead and not blinky.in_box:
                game_state.blinky_x, game_state.blinky_y, game_state.blinky_direction = blinky.move_blinky()
            else:
                game_state.blinky_x, game_state.blinky_y, game_state.blinky_direction = blinky.move_clyde()
            
            if not game_state.pinky_dead and not pinky.in_box:
                game_state.pinky_x, game_state.pinky_y, game_state.pinky_direction = pinky.move_pinky()
            else:
                game_state.pinky_x, game_state.pinky_y, game_state.pinky_direction = pinky.move_clyde()
            
            if not game_state.inky_dead and not inky.in_box:
                game_state.inky_x, game_state.inky_y, game_state.inky_direction = inky.move_inky()
            else:
                game_state.inky_x, game_state.inky_y, game_state.inky_direction = inky.move_clyde()
            
            game_state.clyde_x, game_state.clyde_y, game_state.clyde_direction = clyde.move_clyde()
        
        # Kiểm tra va chạm với chấm (có flag âm thanh)
        if not game_state.level_complete and not game_state.game_won:
            game_state.score, game_state.powerup, game_state.power_counter, game_state.eaten_ghost, \
                ate_dot, ate_power = \
                check_collisions(game_state.level, center_x, center_y, 
                               game_state.player_x, game_state.score, 
                               game_state.powerup, game_state.power_counter, game_state.eaten_ghost)
            
            # Phát âm thanh ăn chấm
            if ate_dot:
                sounds['eat_dot'].play()
            if ate_power:
                sounds['eat_power'].play()
        
        # Kiểm tra va chạm với ghost (có flag âm thanh)
        if not game_state.level_complete and not game_state.game_won:
            lost_life, ate_ghost = check_ghost_collisions(
                game_state, player_circle, blinky, inky, pinky, clyde)
            
            # Phát âm thanh
            if lost_life:
                if game_state.game_over:
                    game_state.update_high_score()
                    sounds['game_over'].play()
                else:
                    sounds['death'].play()
                    sounds['ready'].play()
            if ate_ghost:
                sounds['eat_ghost'].play()
        
        # Hồi sinh ghost
        revive_ghosts(game_state, blinky, inky, pinky, clyde)
        
        # Xử lý events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # ESC → về menu
                    game_state.update_high_score()
                    game_mode = 'menu'
                
                # Bấm bất kỳ phím di chuyển nào sẽ tắt chữ READY! và bắt đầu chơi ngay
                if event.key in [pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP, pygame.K_DOWN]:
                    if game_state.startup_counter < STARTUP_TIME:
                        game_state.startup_counter = STARTUP_TIME
                
                if event.key == pygame.K_RIGHT:
                    game_state.direction_command = 0
                if event.key == pygame.K_LEFT:
                    game_state.direction_command = 1
                if event.key == pygame.K_UP:
                    game_state.direction_command = 2
                if event.key == pygame.K_DOWN:
                    game_state.direction_command = 3
                
                if event.key == pygame.K_SPACE:
                    if game_state.game_over or game_state.game_won:
                        # Về menu khi game over hoặc thắng
                        game_mode = 'menu'
                    elif game_state.level_complete:
                        # Chuyển level tiếp
                        game_state.next_level()
                        sounds['level_up'].play()
                        sounds['ready'].play()
                    else:
                        # Đang chơi bình thường -> Tạm dừng
                        if game_state.startup_counter >= STARTUP_TIME:
                            game_state.paused = True
                            sounds['menu_select'].play()
            

        
        # Cập nhật direction và snap tọa độ để rẽ mượt mà
        old_direction = game_state.direction
        if game_state.direction_command == 0 and game_state.turns_allowed[0]:
            game_state.direction = 0
        elif game_state.direction_command == 1 and game_state.turns_allowed[1]:
            game_state.direction = 1
        elif game_state.direction_command == 2 and game_state.turns_allowed[2]:
            game_state.direction = 2
        elif game_state.direction_command == 3 and game_state.turns_allowed[3]:
            game_state.direction = 3
            
        # Nếu đổi hướng, thực hiện snap tọa độ vào tâm làn đường mới
        if game_state.direction != old_direction:
            num1 = (HEIGHT - 50) // 32
            num2 = WIDTH // 30
            if game_state.direction in [2, 3]:  # Đổi sang đi dọc (UP/DOWN)
                col = (game_state.player_x + 23) // num2
                game_state.player_x = col * num2 + (num2 // 2) - 23
            elif game_state.direction in [0, 1]:  # Đổi sang đi ngang (RIGHT/LEFT)
                row = (game_state.player_y + 24) // num1
                game_state.player_y = row * num1 + (num1 // 2) - 24
        
        # Xử lý teleport
        if game_state.player_x > 900:
            game_state.player_x = -47
        elif game_state.player_x < -50:
            game_state.player_x = 897
        
        pygame.display.flip()
    
    pygame.quit()

if __name__ == '__main__':
    main()
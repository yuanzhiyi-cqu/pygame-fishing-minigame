import random
import pygame


def main() -> None:
    pygame.init()

    font = pygame.font.SysFont(None, 36)

    window_width = 500
    window_height = 700

    screen = pygame.display.set_mode((window_width, window_height))    
    pygame.display.set_caption("Fishing Mini Game")

    clock = pygame.time.Clock()
    running = True

    # 钓鱼槽的位置和大小
    track_x = 200
    track_y = 80
    track_width = 100
    track_height = 500

    # 绿色钓鱼条的位置和大小
    bar_height = 110
    border_width = 4
    
    bar_x = track_x + border_width
    bar_y = track_y + track_height - bar_height - border_width
    bar_width = track_width - 2 * border_width

    bar_velocity = 0.0
    gravity = 0.35
    upward_acceleration = 0.65
    max_speed = 7.0

    # 鱼的初始位置和大小
    fish_width = 40
    fish_height = 24

    fish_x = track_x + (track_width - fish_width) / 2
    fish_y = track_y + 120

    fish_velocity = 2.0
    fish_change_timer = 0

    # 捕获进度变量
    progress = 20.0
    max_progress = 100.0

    catch_speed = 0.35
    escape_speed = 0.18

    # 进度条位置
    progress_x = 350
    progress_y = track_y
    progress_width = 30
    progress_height = track_height

    # 判断成败
    game_over = False
    game_result = ""

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not game_over:

            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                bar_velocity -= upward_acceleration
            else:
                bar_velocity += gravity
            
            # 限制速度
            bar_velocity = max(-max_speed, min(max_speed, bar_velocity))

            bar_y += bar_velocity

            top_limit = track_y + border_width
            bottom_limit = track_y + track_height - bar_height - border_width

            if bar_y < top_limit:
                bar_y = top_limit
                bar_velocity = 0

            if bar_y > bottom_limit:
                bar_y = bottom_limit
                bar_velocity = -bar_velocity * 0.45  # 反弹并减速

            # 鱼定期随机改变速度
            fish_change_timer -= 1

            if fish_change_timer <= 0:
                fish_velocity = random.uniform(-3.5, 3.5)
                fish_change_timer = random.randint(30, 90)

            # 更新鱼的位置
            fish_y += fish_velocity

            # 限制鱼的位置在钓鱼槽内
            fish_top_limit = track_y + border_width
            fish_bottom_limit = track_y + track_height - fish_height - border_width

            if fish_y < fish_top_limit:
                fish_y = fish_top_limit
                fish_velocity = abs(fish_velocity)  # 反弹向下

            if fish_y > fish_bottom_limit:
                fish_y = fish_bottom_limit
                fish_velocity = -abs(fish_velocity)  # 反弹向上

            #判断鱼是否在绿色钓鱼条范围内
            fish_top = fish_y
            fish_bottom = fish_y + fish_height

            bar_top = bar_y
            bar_bottom = bar_y + bar_height

            fish_inside_bar = (
                fish_bottom > bar_top and fish_top < bar_bottom
            )

            # 更新捕获进度
            if fish_inside_bar:
                progress += catch_speed
            else:
                progress -= escape_speed

            progress = max(0, min(max_progress, progress))

            if progress >= max_progress:
                game_over = True
                game_result = "Success!"

            elif progress <= 0:
                game_over = True
                game_result = "Fish escaped!"

        # 每一帧先清空旧画面
        screen.fill((240, 230, 200))
        
        # 绘制钓鱼槽和绿色钓鱼条
        pygame.draw.rect(
            screen,
            (70, 70, 70),
            (track_x, track_y, track_width, track_height),
            border_width,
        )
        pygame.draw.rect(
            screen,
            (80, 190, 90),
            (bar_x, bar_y, bar_width, bar_height),
        )

        # 绘制鱼
        pygame.draw.ellipse(
            screen,
            (220, 100, 80),
            (fish_x, fish_y, fish_width, fish_height),
        )

        # 绘制进度条
        pygame.draw.rect(
            screen,
            (170, 170, 170),
            (progress_x,
             progress_y, 
             progress_width, 
             progress_height),
        )

        filled_height = progress_height * progress / max_progress

        pygame.draw.rect(
            screen,
            (255, 180, 40),
            (progress_x,
             progress_y + (progress_height - filled_height),
             progress_width,
             filled_height),
        )

        if game_over:
            result_surface = font.render(
                game_result,
                True,
                (30, 30, 30),
            )

            result_rect = result_surface.get_rect(
                center=(window_width // 2, 40)
            )

            screen.blit(result_surface, result_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
import pygame

pygame.init()
clock = pygame.time.Clock()

# 1. Fixed variable name to match real_screen
real_screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
real_width, real_height = real_screen.get_size()

black = (0, 0, 0)
green = (0, 200, 0)
fps = 60

# 2. Create the internal game surface (your camera/world view)
cam_w, cam_h = 800, 480
game_surface = pygame.Surface((cam_w, cam_h))

# 3. Define the missing scaling function
def calculate_scale(r_w, r_h):
    scale = max(r_w / cam_w, r_h / cam_h)  # Fills screen without black bars
    new_w = int(cam_w * scale)
    new_h = int(cam_h * scale)
    off_x = (r_w - new_w) // 2
    off_y = (r_h - new_h) // 2
    return new_w, new_h, off_x, off_y

new_width, new_height, offset_x, offset_y = calculate_scale(real_width, real_height)

# --- NEXT: Load images, tile map, player, and controls here ---
player_pos = pygame.Vector2(cam_w // 2, cam_h // 2)

run = True
while run:
    dt = clock.tick(fps) / 1000

    # Check for phone rotation even if VIDEORESIZE doesn't fire
    curr_w, curr_h = real_screen.get_size()
    if (curr_w, curr_h) != (real_width, real_height):
        real_width, real_height = curr_w, curr_h
        new_width, new_height, offset_x, offset_y = calculate_scale(real_width, real_height)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.VIDEORESIZE:
            real_width, real_height = event.w, event.h
            new_width, new_height, offset_x, offset_y = calculate_scale(real_width, real_height)

    # 4. Draw your game world onto game_surface
    game_surface.fill(green)
    pygame.draw.circle(game_surface, (255, 255, 255), player_pos, 20)

    # 5. Scale game_surface and draw it onto real_screen
    real_screen.fill(black)
    scaled_surface = pygame.transform.scale(game_surface, (new_width, new_height))
    real_screen.blit(scaled_surface, (offset_x, offset_y))

    # --- NEXT: Draw touch joysticks/buttons on real_screen here ---

    pygame.display.update()

pygame.quit()

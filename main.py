
import pygame
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH = 1000
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tank Habitat Layer Builder")

# Colors
WHITE = (255, 255, 255)
BLACK = (20, 30, 40)
BLUE = (100, 190, 230)
LIGHT_BLUE = (175, 225, 245)
DARK_BLUE = (35, 110, 170)
SAND = (220, 190, 130)
GREEN = (50, 150, 80)
BROWN = (130, 85, 45)
GRAY = (210, 210, 210)
RED = (220, 70, 70)

# Fonts
font = pygame.font.SysFont("Arial", 20)
small_font = pygame.font.SysFont("Arial", 15)
title_font = pygame.font.SysFont("Arial", 28, bold=True)

clock = pygame.time.Clock()

# Aquarium boundary
TANK = pygame.Rect(260, 110, 680, 450)

# Aquarium layers
layers = [
    {
        "name": "SURFACE LAYER",
        "rect": pygame.Rect(260, 110, 680, 145),
        "color": LIGHT_BLUE
    },
    {
        "name": "MIDDLE LAYER",
        "rect": pygame.Rect(260, 255, 680, 150),
        "color": BLUE
    },
    {
        "name": "BOTTOM LAYER",
        "rect": pygame.Rect(260, 405, 680, 155),
        "color": SAND
    }
]

# Habitat blocks
habitats = [
    {"name": "Water Plants", "color": GREEN},
    {"name": "Rocks", "color": GRAY},
    {"name": "Coral", "color": (230, 100, 120)},
    {"name": "Sand", "color": SAND},
    {"name": "Fish Shelter", "color": BROWN},
    {"name": "Floating Plants", "color": (100, 200, 100)}
]

# Store placed blocks
placed_blocks = []

# Dragging variables
dragging = None
drag_offset_x = 0
drag_offset_y = 0

# Reset button
reset_button = pygame.Rect(40, 570, 150, 45)


def draw_text(text, x, y, color=BLACK, selected_font=font):
    image = selected_font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_tank():

    for layer in layers:

        pygame.draw.rect(
            screen,
            layer["color"],
            layer["rect"]
        )

        pygame.draw.rect(
            screen,
            DARK_BLUE,
            layer["rect"],
            2
        )

        draw_text(
            layer["name"],
            layer["rect"].x + 10,
            layer["rect"].y + 10,
            DARK_BLUE,
            small_font
        )

    pygame.draw.rect(
        screen,
        DARK_BLUE,
        TANK,
        5
    )


def draw_palette():

    draw_text("HABITAT BLOCKS", 30, 85)

    for i, habitat in enumerate(habitats):

        x = 30
        y = 125 + i * 65

        rect = pygame.Rect(x, y, 195, 48)

        pygame.draw.rect(
            screen,
            WHITE,
            rect,
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            habitat["color"],
            (x + 8, y + 8, 32, 32),
            border_radius=5
        )

        pygame.draw.rect(
            screen,
            BLACK,
            rect,
            2,
            border_radius=8
        )

        draw_text(
            habitat["name"],
            x + 48,
            y + 13,
            BLACK,
            small_font
        )


def draw_placed_blocks():

    for block in placed_blocks:

        rect = pygame.Rect(
            block["x"],
            block["y"],
            block["width"],
            block["height"]
        )

        pygame.draw.rect(
            screen,
            block["color"],
            rect,
            border_radius=7
        )

        pygame.draw.rect(
            screen,
            BLACK,
            rect,
            2,
            border_radius=7
        )

        draw_text(
            block["name"],
            block["x"] + 4,
            block["y"] + 10,
            BLACK,
            small_font
        )


def draw_reset_button():

    pygame.draw.rect(
        screen,
        RED,
        reset_button,
        border_radius=8
    )

    draw_text(
        "RESET TANK",
        55,
        582,
        WHITE
    )


def create_block(habitat, x, y):

    return {
        "name": habitat["name"],
        "color": habitat["color"],
        "x": x,
        "y": y,
        "width": 125,
        "height": 40
    }


def draw_interface():

    screen.fill((235, 245, 250))

    draw_text(
        "TANK HABITAT LAYER BUILDER",
        270,
        35,
        DARK_BLUE,
        title_font
    )

    draw_palette()
    draw_tank()
    draw_placed_blocks()
    draw_reset_button()

    draw_text(
        "Drag habitat blocks into the aquarium layers",
        270,
        580,
        BLACK,
        small_font
    )

    pygame.display.update()


# Main application loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = event.pos

            # Reset aquarium
            if reset_button.collidepoint(event.pos):

                placed_blocks.clear()
                dragging = None
                continue

            # Select existing block
            for block in reversed(placed_blocks):

                rect = pygame.Rect(
                    block["x"],
                    block["y"],
                    block["width"],
                    block["height"]
                )

                if rect.collidepoint(event.pos):

                    dragging = block

                    drag_offset_x = mouse_x - block["x"]
                    drag_offset_y = mouse_y - block["y"]

                    break

            # Select a new block from palette
            if dragging is None:

                for i, habitat in enumerate(habitats):

                    palette_rect = pygame.Rect(
                        30,
                        125 + i * 65,
                        195,
                        48
                    )

                    if palette_rect.collidepoint(event.pos):

                        dragging = create_block(
                            habitat,
                            mouse_x - 62,
                            mouse_y - 20
                        )

                        placed_blocks.append(dragging)

                        drag_offset_x = 62
                        drag_offset_y = 20

                        break

        elif event.type == pygame.MOUSEMOTION:

            if dragging is not None:

                mouse_x, mouse_y = event.pos

                dragging["x"] = mouse_x - drag_offset_x
                dragging["y"] = mouse_y - drag_offset_y

        elif event.type == pygame.MOUSEBUTTONUP:

            if dragging is not None:

                rect = pygame.Rect(
                    dragging["x"],
                    dragging["y"],
                    dragging["width"],
                    dragging["height"]
                )

                # Keep blocks inside aquarium
                if not TANK.contains(rect):

                    if dragging in placed_blocks:
                        placed_blocks.remove(dragging)

                dragging = None

    draw_interface()

    clock.tick(60)

pygame.quit()
sys.exit()

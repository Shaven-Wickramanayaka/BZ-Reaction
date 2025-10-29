import pygame as pyg
pyg.init()

screen = pyg.display.set_mode((800, 600))
pyg.display.set_caption("Simple Pygame Window")
running = True
while running:
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            running = False

    # Fill the background with white
    screen.fill((0, 0, 0))

    # Draw a solid blue circle in the center
    pyg.draw.circle(screen, (0, 0, 67), (250, 250), 75)

    # Flip the display
    pyg.display.flip()

# Done! Time to quit.
pyg.quit()
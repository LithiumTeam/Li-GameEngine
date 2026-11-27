### A fully Open-Source game engine that used pygame for creating games with less lines of code
### the reseon of creating this engine is you need to write too much code for a pygame game but
### in this engine you can write less code!
### By : MACsepehri | Li-Team

import LiGameEngine.error as err
import pygame, sys

class LiGameEngine:
    """
        The main class of the LiGameEngine. In this class you will create the base of your game.
        Here you will create the main window, add objects or add a text!
    """

    def __init__(self, size=(500,500), title='Li-GameEngine', fullscreen=False, fps=60) -> None:
        try:
            if (fullscreen):
                self.win = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
            else:
                self.win = pygame.display.set_mode(size)
        except:
            raise err.InvalidWindowSizeType('Invalid size for window size, it must be a tuple with two int value.')
        try:
            pygame.display.set_caption(title)
        except:
            raise err.InvalidCaptionType('Invalid title for game, it must be str.')
        self.clock = pygame.time.Clock()
        if not (isinstance(fps,int)):
            raise err.InvalidFpsType('Invalid FPS type, it must be int.')
        self.fps = fps

    def run(self, update_func=lambda:..., event_func=lambda:..., exit_func=lambda:...) -> None:
        while True:
            for self.event in pygame.event.get():
                if self.event.type == pygame.QUIT:
                    exit_func()
                    sys.exit(0)
                event_func()

            # body of the game is here
            update_func()
            pygame.display.update()


    # available variables
    @property
    def getEvent(self): return self.event

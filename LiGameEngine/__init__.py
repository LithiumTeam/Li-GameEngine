### A fully Open-Source game engine that used pygame for creating games with less lines of code
### the reseon of creating this engine is you need to write too much code for a pygame game but
### in this engine you can write less code!
### By : MACsepehri | Li-Team

import LiGameEngine.error as err
import LiGameEngine.object as Object
import pygame, sys

pygame.init()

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
        self.__displayInfo = pygame.display.Info()


    def loadImage(self, image_path, resize=(0, 0), render=False, pos=(0, 0), middle=(False, False)):
        image = None
        if isinstance(resize, tuple) and len(resize) == 2:
            if resize != (0, 0):
                image = Object.Image(self.win, image_path, resize)
            else:
                image = Object.Image(self.win, image_path)
        else:
            image = Object.Image(self.win, image_path)

        x, y = pos

        if middle[0]:
            x = (self.__displayInfo.current_w - image.getWidth) // 2

        if middle[1]:
            y = (self.__displayInfo.current_h - image.getHeight) // 2

        image.setPos((x, y))

        if not render:
            return image

        image.render()

    def loadRect(self, x, y, width, height, color, render=True, set_inside=False):
        rect = Object.Rect(self.win, x, y, width, height, color, set_inside)
        if render: rect.render()
        else: return rect

    def renderImage(self, obj, pos=(0,0), middle=(False,False)):
        x, y = pos

        if middle[0]:
            x = (self.__displayInfo.current_w - obj.getWidth) // 2

        if middle[1]:
            y = (self.__displayInfo.current_h - obj.getHeight) // 2

        obj.render((x,y))

    def renderText(self, text, color, font=None, pos=(0,0), middle=(False,False)):
        obj = Object.Text(self.win, font, pos)
        obj.create(text, color)

        x, y = pos
        if middle[0]:
            x = (self.__displayInfo.current_w - obj.getWidth) // 2
        if middle[1]:
            y = (self.__displayInfo.current_h - obj.getHeight) // 2
        obj.render((x, y))

    def setBackgroundColor(self, rgb=(255,255,255), hex='#fff'):
        try:
            if isinstance(rgb,tuple):
                try:
                    if len(rgb) == 3:
                        try: self.win.fill(rgb)
                        except: raise err.InvalidRgbColor('Invalid rgb color, it must be a tuple with 3 int starts from 0 up to 255.')
                except:
                    pass
            else:
                try: self.win.fill(hex)
                except: raise err.InvalidHexColor('Invalid hex color, it must be a str that starts with a "#" with minimum 3 number/int up to 6.')
        except:
            pass

    def setBackgroundImage(self, image_path, pos=(0,0), middle=(False,False), resize=(0,0)):
        self.loadImage(image_path, resize, True, pos, middle)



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
            self.clock.tick(self.fps)


    # available variables
    @property
    def getEvent(self): return self.event

    @property
    def getFps(self): return self.fps

    @property
    def getDisplayInfo(self): return self.__displayInfo

    @property
    def getSurface(self): return self.win

### A fully Open-Source game engine that used pygame for creating games with less lines of code
### the reseon of creating this engine is you need to write too much code for a pygame game but
### in this engine you can write less code!
### By : MACsepehri | Li-Team

import pygame

pygame.init()

class BaseObject:
    """
        The base form of any object like a rectangle will connect here.
        Any objects have same data, so there's a BaseObject() class for
        this work.
    """

    def __init__(self, win, obj) -> None:
        self.win = win
        self.obj = obj

    @property
    def getRect(self) -> tuple: return self.obj.get_rect()

    @property
    def getWidth(self) -> int: return self.obj.get_width()

    @property
    def getHeight(self) -> int: return self.obj.get_height()


class Object(BaseObject):
    """
        Use BaseObject() class to create any object that you want!
    """

    def __init__(self) -> None:
        pass

class Image(BaseObject):
    """
        Any image that you see in game made by this class!
    """

    def __init__(self, win, image_path, resize=(0,0)) -> None:
        obj = pygame.image.load(image_path)
        if resize != (0,0):
            obj = pygame.transform.scale(obj, resize)
        super().__init__(win, obj)

    def render(self, pos) -> None:
        self.win.blit(self.obj, pos)

class Rect(BaseObject):
    """
        Any rect that you see in game made by this class!
    """

    def __init__(self, win, x, y, width, height, color) -> None:
        obj = pygame.Rect(x,y,width,height)
        self.color = color
        super().__init__(win, obj)

    def render(self) -> None:
        pygame.draw.rect(self.win, self.color, self.obj)

### A fully Open-Source game engine that used pygame for creating games with less lines of code
### the reseon of creating this engine is you need to write too much code for a pygame game but
### in this engine you can write less code!
### By : MACsepehri | Li-Team

import pygame
import LiGameEngine.keys as keys

pygame.init()

class BaseObject:
    """
        The base form of any object like a rectangle will connect here.
        Any objects have same data, so there's a BaseObject() class for
        this work.
    """

    def __init__(self, win, obj, pos=(0, 0)) -> None:
        self.win = win
        self.obj = obj
        self.movementKeys = []
        self.setPos(pos)

    def addMovementKey(self, key_name, move_direction):
        self.movementKeys.append({
            'keyName': key_name,
            'moveDirection': move_direction
        })

    def collideRect(self, target_object, func=None, *args):
        rect1 = self.getRect()
        rect2 = target_object.getRect()

        result = rect1.colliderect(rect2)

        if result and func is not None:
            func(*args)

        return result

    def update(self, speed):
        getPressed = pygame.key.get_pressed()
        for keyData in self.movementKeys:
            key = keys.KEYS.get(keyData['keyName'], keyData['keyName'])
            if getPressed[key]:
                if keyData['moveDirection'] == 'up':
                    self.pos[1] -= speed
                elif keyData['moveDirection'] == 'down':
                    self.pos[1] += speed
                elif keyData['moveDirection'] == 'right':
                    self.pos[0] += speed
                elif keyData['moveDirection'] == 'left':
                    self.pos[0] -= speed
        self._syncPosition()

    def setPos(self, pos):
        self.pos = [int(pos[0]), int(pos[1])]
        self._syncPosition()

    def _syncPosition(self):
        pass

    @property
    def getRect(self) -> pygame.Rect:
        if isinstance(self.obj, pygame.Rect):
            return self.obj
        return pygame.Rect(self.pos[0], self.pos[1], self.getWidth, self.getHeight)

    @property
    def getWidth(self) -> int: return self.obj.get_width()

    @property
    def getHeight(self) -> int: return self.obj.get_height()


class Object(BaseObject):
    """
        Use BaseObject() class to create any object that you want!
    """

    def __init__(self, win, obj, pos=(0, 0)) -> None:
        super().__init__(win, obj, pos)

    def render(self, func, *args):
        func(*args)


class Image(BaseObject):
    """
        Any image that you see in game made by this class!
    """

    def __init__(self, win, image_path, resize=(0, 0)) -> None:
        obj = pygame.image.load(image_path)
        if resize != (0, 0):
            obj = pygame.transform.scale(obj, resize)
        super().__init__(win, obj, (0, 0))

    def render(self, pos=None) -> None:
        if pos is not None:
            self.setPos(pos)
        self.win.blit(self.obj, self.pos)

class Rect(BaseObject):
    """
        Any rect that you see in game made by this class!
    """

    def __init__(self, win, x, y, width, height, color) -> None:
        self.color = color
        super().__init__(win, pygame.Rect(int(x), int(y), int(width), int(height)), (x, y))

    def _syncPosition(self):
        self.obj.topleft = self.pos

    def render(self, pos=None) -> None:
        if pos is not None:
            self.setPos(pos)
        pygame.draw.rect(self.win, self.color, self.obj)

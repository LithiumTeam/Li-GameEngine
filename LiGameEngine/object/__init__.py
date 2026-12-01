### A fully Open-Source game engine that used pygame for creating games with less lines of code
### the reseon of creating this engine is you need to write too much code for a pygame game but
### in this engine you can write less code!
### By : MACsepehri | Li-Team

import pygame, os
import LiGameEngine.keys as keys

pygame.init()

class BaseObject:
    """
        The base form of any object like a rectangle will connect here.
        Any objects have same data, so there's a BaseObject() class for
        this work.
    """

    def __init__(self, win, obj, pos=(0, 0), set_inside=False):
        self.win = win
        self.obj = obj
        self.set_inside = set_inside
        self.movementKeys = []
        self.setPos(pos)

    def addMovementKey(self, key_name, move_direction):
        self.movementKeys.append({
            'keyName': key_name,
            'moveDirection': move_direction
        })

    def collideRect(self, target_object, func=None, *args):
        result = self.getRect.colliderect(target_object.getRect)

        if result and callable(func):
            func(*args)

        return result

    def update(self, speed):
        getPressed = pygame.key.get_pressed()

        for keyData in self.movementKeys:
            key = keys.KEYS.get(
                keyData['keyName'],
                keyData['keyName']
            )

            if getPressed[key]:
                direction = keyData['moveDirection']

                if direction == 'up':
                    self.pos[1] -= speed
                elif direction == 'down':
                    self.pos[1] += speed
                elif direction == 'right':
                    self.pos[0] += speed
                elif direction == 'left':
                    self.pos[0] -= speed

        if self.set_inside:
            rect = self.getRect

            self.pos[0] = max(
                0,
                min(self.pos[0], self.win.get_width() - rect.width)
            )

            self.pos[1] = max(
                0,
                min(self.pos[1], self.win.get_height() - rect.height)
            )

        self._syncPosition()

    def setPos(self, pos):
        self.pos = [int(pos[0]), int(pos[1])]
        self._syncPosition()

    def _syncPosition(self):
        self.obj.topleft = self.pos

    @property
    def getRect(self) -> pygame.Rect:
        if isinstance(self.obj, pygame.Rect):
            return self.obj

        return pygame.Rect(
            self.pos[0],
            self.pos[1],
            self.getWidth,
            self.getHeight
        )

    @property
    def getWidth(self) -> int:
        if isinstance(self.obj, pygame.Rect):
            return self.obj.width
        return self.obj.get_width()

    @property
    def getHeight(self) -> int:
        if isinstance(self.obj, pygame.Rect):
            return self.obj.height
        return self.obj.get_height()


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

    def __init__(self, win, image_path, resize=(0, 0), set_inside=False) -> None:
        if not os.path.exists(image_path):
            raise FileNotFoundError('The given path for image not found.')

        obj = pygame.image.load(image_path)
        if resize != (0, 0):
            obj = pygame.transform.scale(obj, resize)
        super().__init__(win, obj, (0, 0), set_inside)

    def render(self, pos=None) -> None:
        if pos is not None:
            self.setPos(pos)
        self.win.blit(self.obj, self.pos)

class Rect(BaseObject):
    """
        Any rect that you see in game made by this class!
    """

    def __init__(self, win, x, y, width, height, color, set_inside=False) -> None:
        self.color = color
        super().__init__(win, pygame.Rect(int(x), int(y), int(width), int(height)), (x, y), set_inside)

    def render(self, pos=None) -> None:
        if pos is not None:
            self.setPos(pos)
        pygame.draw.rect(self.win, self.color, self.obj)

class Text(BaseObject):
    """
        Any text that you see in game made by this class!
    """

    def __init__(self, win, font, pos):
        if font is None:
            font = pygame.font.Font(None, 20)
        self.font = font
        self.obj = None
        super().__init__(win, self.obj, pos)

    def _syncPosition(self):
        # A Text object holds a surface, not a rect, so there is nothing
        # to keep in sync here. Position is applied to the window at blit time.
        pass

    def create(self, text, color):
        if isinstance(self.font, Font):
            self.obj = self.font.render(text, color)
        else:
            self.obj = self.font.render(text, True, color)

    def render(self, pos=None):
        if pos is not None:
            self.setPos(pos)
        self.win.blit(self.obj, self.pos)

class Font:
    """
        For loading any fonts from your system or a file,
        you need to use this class.
    """

    def __init__(self, win, font='', systemFont=False, fontSize=20):
        self.win = win
        if font == '' and not systemFont:
            raise ValueError('Unexcpected values, both of them are invalid!')
        if systemFont:
            self.font = pygame.font.SysFont(font, fontSize)
        else:
            try:
                self.font = pygame.font.Font(font, fontSize)
            except:
                raise ValueError('Please enter a valid font path.')

    def render(self, text, color='white'):
        return self.font.render(text, True, color)
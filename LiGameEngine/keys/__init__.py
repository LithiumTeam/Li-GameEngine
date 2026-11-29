### A fully Open-Source game engine that used pygame for creating games with less lines of code
### the reseon of creating this engine is you need to write too much code for a pygame game but
### in this engine you can write less code!
### By : MACsepehri | Li-Team

import pygame

KEYS = {
    **{chr(i).upper(): getattr(pygame, f"K_{chr(i)}") for i in range(ord('a'), ord('z') + 1)},
    **{str(i): getattr(pygame, f"K_{i}") for i in range(10)},
    **{f"F{i}": getattr(pygame, f"K_F{i}") for i in range(1, 16)},
    "UP": pygame.K_UP,
    "DOWN": pygame.K_DOWN,
    "LEFT": pygame.K_LEFT,
    "RIGHT": pygame.K_RIGHT,
    "SPACE": pygame.K_SPACE,
    "ENTER": pygame.K_RETURN,
    "ESC": pygame.K_ESCAPE,
    "TAB": pygame.K_TAB,
    "BACKSPACE": pygame.K_BACKSPACE,
    "DELETE": pygame.K_DELETE,
    "INSERT": pygame.K_INSERT,
    "HOME": pygame.K_HOME,
    "END": pygame.K_END,
    "PAGEUP": pygame.K_PAGEUP,
    "PAGEDOWN": pygame.K_PAGEDOWN,
    "LSHIFT": pygame.K_LSHIFT,
    "RSHIFT": pygame.K_RSHIFT,
    "LCTRL": pygame.K_LCTRL,
    "RCTRL": pygame.K_RCTRL,
    "LALT": pygame.K_LALT,
    "RALT": pygame.K_RALT,
    "COMMA": pygame.K_COMMA,
    "PERIOD": pygame.K_PERIOD,
    "SLASH": pygame.K_SLASH,
    "BACKSLASH": pygame.K_BACKSLASH,
    "SEMICOLON": pygame.K_SEMICOLON,
    "QUOTE": pygame.K_QUOTE,
    "LEFTBRACKET": pygame.K_LEFTBRACKET,
    "RIGHTBRACKET": pygame.K_RIGHTBRACKET,
    "MINUS": pygame.K_MINUS,
    "EQUALS": pygame.K_EQUALS,
    "BACKQUOTE": pygame.K_BACKQUOTE,
    **{f"KP{i}": getattr(pygame, f"K_KP{i}") for i in range(10)},
    "KP_ENTER": pygame.K_KP_ENTER,
    "KP_PLUS": pygame.K_KP_PLUS,
    "KP_MINUS": pygame.K_KP_MINUS,
    "KP_MULTIPLY": pygame.K_KP_MULTIPLY,
    "KP_DIVIDE": pygame.K_KP_DIVIDE,
    "KP_PERIOD": pygame.K_KP_PERIOD,
    "CAPSLOCK": pygame.K_CAPSLOCK,
    "NUMLOCK": pygame.K_NUMLOCK,
    "SCROLLLOCK": pygame.K_SCROLLLOCK,

    # Other
    "PRINTSCREEN": pygame.K_PRINTSCREEN,
    "PAUSE": pygame.K_PAUSE,
    "MENU": pygame.K_MENU,
}

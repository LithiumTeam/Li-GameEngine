from LiGameEngine import LiGameEngine
from LiGameEngine.object import Font

app = LiGameEngine(title='Sample Game')

def update():
    app.renderText('hello', 'blue', Font(app.getSurface, 'AR PL UKai CN', True))
    app.setBackgroundColor()

app.run(update)

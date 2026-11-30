from LiGameEngine import LiGameEngine

app = LiGameEngine()

rect = app.loadRect(100, 200, 64, 64, 'blue', render=False,set_inside=True)
rect.addMovementKey('W', 'up')
rect.addMovementKey('S', 'down')
rect.addMovementKey('A', 'left')
rect.addMovementKey('D', 'right')

bird = app.loadImage('bird.png', pos=(300, 100), render=False)
bird.addMovementKey('UP', 'up')
bird.addMovementKey('DOWN', 'down')
bird.addMovementKey('LEFT', 'left')
bird.addMovementKey('RIGHT', 'right')

def update():
    app.setBackgroundColor()
    rect.update(5)
    rect.render()
    bird.update(5)
    bird.render()

app.run(update)

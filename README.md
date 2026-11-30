# Li-GameEngine
An engine that made pygame to use easier for anyone and create games with less lines of code.

# Usage
For creating a sample window
```python
from LiGameEngine import LiGameEngine

app = LiGameEngine(size=(500,500), title='Li-GameEngine', fullscreen=False, fps=60)
app.run(update_func=lambda:...,event_func=lambda:...,exit_func=lambda:...)
```

or you can create a rect!
```python
from LiGameEngine import LiGameEngine

def update():
    rect.render()

app = LiGameEngine(size=(500,500), title='Li-GameEngine', fullscreen=False, fps=60)
rect = app.loadRect(100, 200, 64, 64, 'blue', render=False,set_inside=True)
app.run(update_func=update)
```

and for adding movement :
```python
rect.addMovementKey('UP', 'up') # first value is the key name and second value set the direction (UP/DOWN/LEFT/RIGHT)
```

How you load Image or create Rect? it use BaseObject() class. let's talk about some points of this class :
<ul>
  <li>It has some base functions that can help you like collideRect() or getWidth() / getHeight()</li>
  <li>You can use that class to create your own objects too!</li>
</ul>

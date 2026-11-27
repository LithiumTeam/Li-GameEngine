from LiGameEngine import LiGameEngine

app = LiGameEngine()
app.run(lambda: app.loadImage('bird.png',(0,0),True,(100,100),(False,False)))

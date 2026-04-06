import pygame as py
import random as rm

py.init()

tela = py.display.set_mode((300,200))
py.display.set_caption("Tocando música")

py.mixer.music.load('Metade Da Estrada.mp3')
py.mixer.music.play()

exec = True
while exec:
    for evento in py.event.get():
        if evento.type == py.QUIT:
            py.mixer.music.stop()
            exec = False
    r = rm.randint (0,255)
    g = rm.randint (0,255)
    b = rm.randint (0,255)
    tela.fill((r,g,b))
    py.display.flip() 
    py.time.Clock().tick(5) 
py.quit()        


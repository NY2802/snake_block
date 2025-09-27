import pygame
from pyexpat.errors import messages
from pygame import *
from sys import exit
from time import sleep
from random import randint

init()
sc=display.set_mode((600,600))
white=(255,255,255)
cor_head=[300,300]
green=(0,255,0)
red=(255,0,0)
nap="up"
tails=[[0,0],[0,0]]
apple=[randint(0,29)*20,randint(0,29)*20]
font_style=font.SysFont("Arial",20)
def messege(msg,color):
    font=font_style.render(msg,True,color)
    sc.blit(font,[200,300])
    display.flip()
while True:
    sc.fill(white)
    for eve in event.get():
        if eve.type==QUIT:
            quit()
            exit()
        if eve.type==KEYDOWN:
            if eve.key==K_ESCAPE:
                quit()
                exit()
            if eve.key==K_w:
                nap="up"
            if eve.key==K_s:
                nap="down"
            if eve.key==K_a:
                nap="lef"
            if eve.key==K_d:
                nap="rig"
    if cor_head == apple:
        apple = [randint(0, 29) * 20, randint(0, 29) * 20]
        tails.append(0)

    for i in list(range(len(tails))):#[::-1]:
        if i==0:
            tails[0]=cor_head
        else:
            print(tails[i], tails2[i - 1])
            tails[i]=tails2[i-1]

    if nap=="up":
        cor_head[1]-=20
    elif nap=="down":
        cor_head[1]+=20
    elif nap=="lef":
        cor_head[0]-=20
    elif nap=="rig":
        cor_head[0]+=20
    if cor_head[0]>600 or cor_head[0]<0 or cor_head[1]>600 or cor_head[1]<0:
        messege("Game Over",(0,0,0))
        sleep(2)
        quit()
        exit()
    draw.rect(sc,green,(cor_head[0],cor_head[1],20,20))
    for tail in tails:
        draw.rect(sc,green,(tail[0],tail[1],20,20))
    draw.rect(sc,red,(apple[0],apple[1],20,20))
    display.flip()
    sleep(0.14)
    print(tails)
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 27 01:58:44 2025

@author: bill
"""

import pygame
import random

from Circ import Circ

def randColor():
    rd = random.randint(20, 255)
    gr = random.randint(20, 255)
    bl = random.randint(20, 255)
    
    return pygame.Color(rd, gr, bl)

elapsed = 0
timer = 0

count = 0

APP_WIDTH = 1280
APP_HEIGHT = 720

BACK_COLOR = pygame.Color(0, 0, 0)
        
# pygame setup
pygame.init()

# use one or the other APP_size or FULLSCREEN

#screen = pygame.display.set_mode((APP_WIDTH , APP_HEIGHT))
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

# animation timing and test to stop it
clock = pygame.time.Clock()
running = True

# class to handle circle list

class CircList():
    def __init__(self, n):
        self.n = n
        self.c_list = []
        
    def getList(self):
        return self.c_list
    
    def add(self, circ):
        self.c_list.append(circ)
        return len(self.c_list)
    
    def rem(self, index):
        self.c_list.remove(index)
        
    def clearList(self):
        self.c_list = []
        
    def makeList(self):
        if len(self.c_list) > 0:
            self.clearList()
            
        sx = screen.get_width()
        sy = screen.get_height()
        
        for i in range(self.n):
            x = random.randint(20, sx - 20)
            y = random.randint(20, sy - 20)
            
            xv = random.randint(15, 20)
            
            # reverse direction at random (1.0 is max, so 0.5 is about half the times) 
            if random.random() < 0.5:
                xv *= -1
                
            yv = random.randint(15, 20)
            if random.random() < 0.5:
                yv *= -1
            
            rad = random.randint(1, 5)
            clr = randColor()

            self.c_list.append(Circ(screen, x, y, rad, clr, xv, yv))
            
            # mirror x
            self.c_list.append(Circ(screen, sx - x, y, rad, clr, xv * -1, yv))

            # mirror y
            self.c_list.append(Circ(screen, x, sy - y, rad, clr, xv, yv * -1))
            
            # mirror x and y
            self.c_list.append(Circ(screen, sx - x, sy - y, rad, clr, xv * -1, yv * -1))
            
            
# list instance
cl = CircList(16)
cl.makeList()

# hide mouse cursor            
pygame.mouse.set_visible(False)

# fill the screen with a color to wipe away anything from last frame
screen.fill(BACK_COLOR)

sw = screen.get_width()
sh = screen.get_height()

# start animation loop
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT or event.type == pygame.MOUSEBUTTONUP:
            running = False
            
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                running = False
                               
    elapsed += clock.get_time()
    timer += clock.get_time()
    
    if elapsed > 30000:
        screen.fill(BACK_COLOR)
        cl.makeList()
        
        elapsed = 0
    
    if timer > 60:
        #screen.fill(BACK_COLOR)
    
        for i in cl.getList():
            i.x_prev = i.x
            i.y_prev = i.y
            
            i.x += i.vx * random.randint(0, 2)
            if i.x > sw:
                i.vx *= -1
            if i.x < 0:
                i.vx *= -1
                
            i.y += i.vy * random.randint(0, 2)
            if i.y >  sh:
                i.vy *= -1
            if i.y < 0:
                i.vy *= -1
                
            i.draw()
            
        timer = 0
        
    # flip() the display to put your work on screen
    pygame.display.flip()
            
    clock.tick(30)  # limits FPS to 30

pygame.mouse.set_visible(True)
pygame.quit()

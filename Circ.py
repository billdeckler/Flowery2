#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 29 22:01:37 2025

@author: bill
"""
import pygame.draw
import math

class Circ():
    def __init__(self, surf, x, y, radius, colr, vx=0, vy=0):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = colr
        
        self.vx = vx
        self.vy = vy
        
        self.x_prev = x
        self.y_prev = y
        
        self.surf = surf
        
    def draw(self):
        pygame.draw.circle(self.surf, self.color, (self.x, self.y), self.radius)
        pygame.draw.line(self.surf, self.color, (self.x_prev, self.y_prev), (self.x, self.y),
                         width=self.radius)
        
    def move(self):
        self.x += self.vx
        self.y += self.vy       

class PivCirc(Circ):
    def __init__(self, surf, colr, xpiv, ypiv, siz, dist, angle):
        super().__init__(surf, xpiv, ypiv, siz, colr)
        self.xpiv = xpiv
        self.ypiv = ypiv
        self.dist = dist
        self.angle = angle
        self.da = math.pi / 24
        
    def rotate(self):
        self.angle += self.da
        if self.angle > 2 * math.pi:
            self.angle = 0
        
        self.x = self.xpiv + math.cos(self.angle) * self.dist
        self.y = self.ypiv - math.sin(self.angle) * self.dist
        
    def movePiv(self, x, y, ang):
        self.xpiv = x
        self.ypiv = y
        
        self.angle = ang
        self.rotate()
        
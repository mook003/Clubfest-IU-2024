#!/usr/bin/env python
# I am Zlobniy Lisia. I will kill all of you! oua-ha-ha-ha-ha!

from typing import List
import pygame as pg
import pygame._sdl2.controller

import URBasic
import URBasic.robotModel
import URBasic.urScriptExt

import json

SHIFT_COEF = 0.1
HOST = "172.31.1.26"

def main():


    print("Position send")        
        
    workingZone = {
                    "minX": -1.025,
                    "maxX": -0.487,
                    "minY": -0.4,
                    "maxY": 0.4,
                    "minZ": -0.120,
                    "maxZ": 0.2,
                    }

    x_axis, y_axis, z_axis, actor_status = 0,0,0,0
        
    pg.init()
    pygame._sdl2.controller.init()
    pygame._sdl2.controller.Controller(0).init()

    while True:
        for e in pg.event.get():
            if (e.type == 1536):
                
                joyValue = e.dict.get('value')*SHIFT_COEF
                
                if (e.dict.get('axis') == 0 ):
                    x_axis =e.dict.get('value')*SHIFT_COEF
                elif (e.dict.get('axis') == 1):
                    y_axis =  e.dict.get('value')*SHIFT_COEF
                elif (e.dict.get('axis') == 3 ):
                    z_axis = e.dict.get('value')*SHIFT_COEF
                    
            elif (e.type == 1539):
                
                if (e.dict.get('button') == 12):
                    actor_status = -1
                elif (e.dict.get('button') == 11):
                    actor_status = 1
                elif (e.type == 1540 and e.dict.get('button') in [11,12]):
                    actor_status = 0

            print(x_axis, y_axis, z_axis, actor_status)
                        
if __name__ == "__main__":
        main()

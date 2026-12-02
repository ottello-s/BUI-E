from GeomElement2D import GeomElement2D
import math


class Circle(GeomElement2D):
    def __init__(self, diameter, color,uhrzeig):
        self.diameter = diameter
        self.color = color 
        self.uhrzeig = uhrzeig 

    @classmethod 
    def from_json(cls, data):
        diameter = float(data["Durchmesser"])
        color = str(data["Farbe"])
        uhrzeig = bool(data["Clockwise"])
        return cls(diameter,color, uhrzeig)

    def calc_area(self):
        a = math.pi * self.diameter
        return a

    def calc_perimeter(self):
        return math.pi * self.diameter

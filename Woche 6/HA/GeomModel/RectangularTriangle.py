from GeomElement2D import GeomElement2D
import math

class RectangularTriangle(GeomElement2D):
    def __init__(self,basis, height):
        self.basis = basis
        self.height = height 
    
    @classmethod 
    def from_json(cls, data):
        basis = float(data["Basis"])
        height = float(data["Hoehe"])
        return cls(basis, height)

    def calc_area(self):
        return self.basis * self.height* 0.5

    def calc_perimeter(self):
            return math.sqrt(self.basis**2 + self.height**2)*2 + self.basis
from GeomElement2D import GeomElement2D


class Rectangle(GeomElement2D):
    def __init__(self, width, height):
        self.width = width
        self.height = height 

    @classmethod 
    def from_json(cls, data):
        width = float(data["Breite"])
        height =float(data["Hoehe"])
        return cls(width, height)

    def __init__(self, width: float, height: float):
        self.width: float = width
        self.height: float = height

    def calc_area(self) -> float:
        return self.width * self.height

    def calc_perimeter(self) -> float:
        return 2 * (self.width + self.height)



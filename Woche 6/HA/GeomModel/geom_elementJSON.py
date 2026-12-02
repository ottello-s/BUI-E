import json
from pprint import pprint 
from GeomElement2D import GeomElement2D
from GeomElement import GeomElement
from Rectangle import Rectangle
from RectangularTriangle import RectangularTriangle
from Circle import Circle


def load_json_from_path(path):
    with open(path) as f:
        return json.load(f)
   

obj1 = load_json_from_path("duval.json")


objects = []

for i in obj1["data"]:

    typ = i["Typ"]
    data = i["Eigenschaften"]

    if typ == "Rechteck":
        obj = Rectangle.from_json(data)

    elif typ == "Dreieck":
        obj = RectangularTriangle.from_json(data)

    elif typ == "Kreis":
        obj = Circle.from_json(data)
    else:
        continue

    objects.append(obj)


for obj in objects:
    print(type(obj).__name__, vars(obj))
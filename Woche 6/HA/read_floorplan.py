from pprint import pprint 
from pathlib import Path
import xml.dom.minidom
import matplotlib.pyplot as plt


class Wall:
    def __init__(self, name, representation):
        self.name = name
        self.representation = representation

doc = xml.dom.minidom.parse("floorplan.xml")


all_components = doc.getElementsByTagName("Components")



pointlist = []
for i in all_components:
    all_walls = i.getElementsByTagName("Wall")
    for j in all_walls:
        name = j.getElementsByTagName("Name")[0].firstChild.data
        representation = j.getElementsByTagName("Representation")[0]

        points = []
        for p in representation.getElementsByTagName("Point"):
            x = float(p.getElementsByTagName("x")[0].getAttribute("val"))
            y = float(p.getElementsByTagName("y")[0].getAttribute("val"))
            points.append((x,y))
        wall = Wall(name, points)
        pointlist.append(wall)


for wall in pointlist:
    x_values = [p[0] for p in wall.representation]
    y_values = [p[1] for p in wall.representation]

    if wall.representation[0] != wall.representation[-1]:
        x_values.append(x_values[0])
        y_values.append(y_values[0])

    if "250" in wall.name:
        color = "red"
    elif "200" in wall.name:
        color = "blue"
    else:
        color = "grey"

    plt.plot(x_values, y_values, color=color)


plt.xlabel("X")
plt.ylabel("Y")
plt.title("Floorplan")
plt.axis("equal")
plt.grid(True)
plt.show()

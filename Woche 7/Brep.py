from Facet import Facet
from Vertex import Vertex
import numpy as np

from matplotlib import pyplot as plt

class Brep:

    def __init__(self, list_of_facets):
        self.facets = list_of_facets

    def show(self):
        fig, ax = plt.subplots(subplot_kw={'projection': '3d'})
        for face in self.facets:
            face.plot_3d(ax)
            print(face.plot_3d(ax))

        plt.show()


    @classmethod
    def from_STL(cls, filepath):

        with open(filepath) as f:
            text = f.read()


        # Zeilen Splitten
        lines = text.split("\n")

        lines = lines[1:-2]

        facets = []

        n = len(lines)

        for i in range(0, n, 7):

            # Schritt 1: Zahlenwerte aus dem Text herauslesen
            vertex_list_1 = lines[i + 2].split()[1:]
            vertex_list_2 = lines[i + 3].split()[1:]
            vertex_list_3 = lines[i + 4].split()[1:]

            # Schritt 2: Aus Zahlenwerten Vertex-Objekte erstellen
            v1 = Vertex(*vertex_list_1)
            v2 = Vertex(*vertex_list_2)
            v3 = Vertex(*vertex_list_3)

            # Facette erstellen

            facet = Facet(v1, v2, v3)

            facets.append(facet)

        return cls(facets)


    def to_STL(self, filepath):


        #print(f"{zahl:e}")


        with open(filepath, "w") as f:
            f.write("solid ASCII\n")

            
            for facet in self.facets:
                f.write(f"  facet normal {0:e} {0:e} {0:e}\n")
                f.write("    outer loop\n")
                for vertex in (facet.v1, facet.v2, facet.v3):
                    f.write(f"      vertex   {vertex.x:e} {vertex.y:e} {vertex.z:e}\n")
                f.write("      endloop\n")
                f.write("    endfacet\n")
            f.write(f"endsolid\n")


#with open("demofile.txt", "a") a to append
#instance methon not = class method (returns new brep)
    @classmethod
    def create_cuboid(cls,mitte = [0,0,0], länge = 1):

        eckpunkte = []
        h = länge*0.5
        for i in range(8):
            x = mitte[0] + (h if i & 1 else -h)
            y = mitte[1] + (h if i & 2 else -h)
            z = mitte[2] + (h if i & 4 else -h)
            eckpunkte.append(Vertex(x, y, z))

        facets = []
        dreiecke = [
            (0, 1, 3), (0, 3, 2),  
            (4, 6, 7), (4, 7, 5),  
            (0, 4, 5), (0, 5, 1),  
            (2, 3, 7), (2, 7, 6),  
            (0, 2, 6), (0, 6, 4),
            (1, 5, 7), (1, 7, 3),
        ]
        for a,b,c in dreiecke:

                    # Schritt 2: Aus Zahlenwerten Vertex-Objekte erstellen
                    v1 = eckpunkte[a]
                    v2 = eckpunkte[b]
                    v3 = eckpunkte[c]
        
                    # Facette erstellen
        
                    facet = Facet(v1, v2, v3)
        
                    facets.append(facet)
        
        return cls(facets)



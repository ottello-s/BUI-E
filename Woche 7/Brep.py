from Facet import Facet
from Vertex import Vertex

from matplotlib import pyplot as plt

class Brep:

    def __init__(self, list_of_facets):
        self.facets = list_of_facets

    def show(self):
        fig, ax = plt.subplots(subplot_kw={'projection': '3d'})
        for face in self.facets:
            face.plot_3d(ax)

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


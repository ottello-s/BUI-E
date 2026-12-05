from Vertex import Vertex

class Facet:

    def __init__(self, v1, v2, v3):
        self.v1: Vertex = v1
        self.v2: Vertex = v2
        self.v3: Vertex = v3

    def plot_3d(self, ax):

        ax.plot3D([self.v1.x, self.v2.x], [self.v1.y, self.v2.y], [self.v1.z, self.v2.z])
        ax.plot3D([self.v2.x, self.v3.x], [self.v2.y, self.v3.y], [self.v2.z, self.v3.z])
        ax.plot3D([self.v1.x, self.v3.x], [self.v1.y, self.v3.y], [self.v1.z, self.v3.z])

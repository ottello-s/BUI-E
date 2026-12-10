from Vertex import Vertex


class Facet:

    def __init__(self, v1, v2, v3):
        self.v1: Vertex = v1
        self.v2: Vertex = v2
        self.v3: Vertex = v3

    def show(self, ax, style="-xk"):
        ax.plot3D([self.v1.x, self.v2.x], [self.v1.y, self.v2.y], [self.v1.z, self.v2.z], style)
        ax.plot3D([self.v2.x, self.v3.x], [self.v2.y, self.v3.y], [self.v2.z, self.v3.z], style)
        ax.plot3D([self.v3.x, self.v1.x], [self.v3.y, self.v1.y], [self.v3.z, self.v1.z], style)

    def test_intersection(self, f) -> bool:
        # self: T1
        # f: T2

        # Vertex preparation as np.array


        # Ebenengleichung für pi2


        # Abstände der Knoten Dreieck 1 zu Ebene pi2


        # Ebenengleichung für pi1

        # Abstände der Knoten Dreieck 2 zu Ebene pi1


        # alle Knoten von Dreieck 1 über oder unter Ebene pi2?


        # alle Knoten von Dreieck 2 über oder unter Ebene pi1?


        # Dreiecke konplanar?
        # > in diesem Fall abbrechen

        # Richtungsvektor der Schnittlinie zwischen pi1 und pi2


        #calculate t1 and t2, equation for t2 can be deducted from the given equation for t1
        #take a close look on how the edges V0_1-V1_1 and V1_1-V2_1 are calculated
        #the formula shown only works when V0_1 and V2_1 are on the same side of the plane created by the other triangle
        #check which pair of vertices is on the same side
        #You need to find a way to generalize your code so that it doesn't matter which two of the three vertices of a triangle are on the same side.
        #this is the most challenging part of the task :)
        #the distances d of two vertices that lie on the same side have the same sign
        # if you have calculated t1/2 for both triangles you need to check if the intervalls defined by t1/2 do overlap

        # project the vertices onto the Line (3)

        # figure out which point is 'alone' on one side

        # calculate intersection intervals

        # same for T2

        # sort ts and check if the sorted intersections overlap

        pass

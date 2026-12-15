from Vertex import Vertex
import numpy as np

from matplotlib import pyplot as plt


class Facet:

    def __init__(self, v1, v2, v3):
        self.v1: Vertex = v1
        self.v2: Vertex = v2
        self.v3: Vertex = v3

    def show(self, ax, style="-xk"):
        ax.plot3D([self.v1.x, self.v2.x], [self.v1.y, self.v2.y], [self.v1.z, self.v2.z], style)
        ax.plot3D([self.v2.x, self.v3.x], [self.v2.y, self.v3.y], [self.v2.z, self.v3.z], style)
        ax.plot3D([self.v3.x, self.v1.x], [self.v3.y, self.v1.y], [self.v3.z, self.v1.z], style)

    # def show(self):
    #     fig, ax = plt.subplots(subplot_kw={'projection': '3d'})
    #     for face in self.facets:
    #         face.plot_3d(ax)
    #         print(face.plot_3d(ax))

    #     plt.show()


    def test_intersection(self, f) -> bool:
        # self: T1
        T1 = self 

        # f: T2
        T2 = f

        # Vertex preparation as np.array
        T1 = np.array([[T1.v1.x, T1.v1.y, T1.v1.z],
                      [T1.v2.x, T1.v2.y, T1.v2.z],
                      [T1.v3.x, T1.v3.y, T1.v3.z]])
        T2 = np.array([[T2.v1.x, T2.v1.y, T2.v1.z],
                      [T2.v2.x, T2.v2.y, T2.v2.z],
                      [T2.v3.x, T2.v3.y, T2.v3.z]])

        # Ebenengleichung für pi2
        n2 = np.cross((T2[1]-T2[0]),(T2[2]-T2[0]))
        d2 = -np.dot(n2,T2[0])
        pi2 = np.dot(n2,T2[1]) + d2

        # Abstände der Knoten Dreieck 1 zu Ebene pi2
        d1pi2 = np.array([(np.dot(n2,T1[0]) + d2),(np.dot(n2,T1[1]) + d2),(np.dot(n2,T1[2]) + d2)])

        # Ebenengleichung für pi1
        n1 = np.cross((T1[1]-T1[0]),(T1[2]-T1[0]))
        d1 = -np.dot(n1,T1[0])
        pi1 = np.dot(n1,T1[1]) + d1

        # Abstände der Knoten Dreieck 2 zu Ebene pi1
        d2pi1 = np.array([(np.dot(n1,T2[0]) + d1),(np.dot(n1,T2[1]) + d1),(np.dot(n1,T2[2]) + d1)])

        epsilon = 1e-4
        coplanar = (
            np.allclose(d1pi2, 0, atol=epsilon) and
            np.allclose(d2pi1, 0, atol=epsilon)
        )
        if coplanar:
            print("//////////////////////Dreiecke koplanar!//////////////////")
            return False

        # alle Knoten von Dreieck 1 über oder unter Ebene pi2?
        n = p = 0
        for i in d1pi2:
            if i < 0:
                n+=1
            elif i >= 0:
                p+=1

        if n > p:
            alone1 = np.argmax(d1pi2)
        elif p > n:
            alone1 = np.argmin(d1pi2)
        if n == 3 or p == 3:
            print("keine Schnittlinie")
            return False
        
        # alle Knoten von Dreieck 2 über oder unter Ebene pi1?
        n = p = 0
        for i in d2pi1:
            if i < 0:
                n+=1
            elif i >= 0:
                p+=1

        if n > p:
            alone2 = np.argmax(d2pi1)
        elif p > n:
            alone2 = np.argmin(d2pi1)
        if n == 3 or p == 3:
            print("keine Schnittlinie")
            return False


        # Dreiecke konplanar?
        # > in diesem Fall abbrechen
       
        ##### vor unter über Prüfung  

        # Richtungsvektor der Schnittlinie zwischen pi1 und pi2
        D = np.cross(n1,n2)

        #calculate t1 and t2, equation for t2 can be deducted from the given equation for t1
        #take a close look on how the edges V0_1-V1_1 and V1_1-V2_1 are calculated
        #the formula shown only works when V0_1 and V2_1 are on the same side of the plane created by the other triangle
        #check which pair of vertices is on the same side
        #You need to find a way to generalize your code so that it doesn't matter which two of the three vertices of a triangle are on the same side.
        #this is the most challenging part of the task :)
        #the distances d of two vertices that lie on the same side have the same sign
        # if you have calculated t1/2 for both triangles you need to check if the intervalls defined by t1/2 do overlap



        #"""SET alone1/2 POINT AS THE ONE ON THE OTHER SIDE"""
        # project the vertices onto the Line (3)
        #pv1 = np.array([np.dot(D,T1[0]),np.dot(D,T1[1]),np.dot(D,T1[2])])
        #pv2 = np.array([np.dot(D,T2[0]),np.dot(D,T2[1]),np.dot(D,T2[2])])

        axis = np.argmax(np.abs(D))
        pv1 = T1[:, axis]
        pv2 = T2[:, axis]

        # figure out which point is 'alone' on one side
        #"""[alone1]"""
        prev1 = (alone1 - 1) % 3
        next1 = (alone1 + 1) % 3

        # calculate intersection intervals
        t1 = pv1[prev1] + (pv1[alone1]-pv1[prev1]) * ( d1pi2[prev1] / (d1pi2[prev1]-d1pi2[alone1])  )
        t2 = pv1[next1] + (pv1[alone1]-pv1[next1]) * ( d1pi2[next1] / (d1pi2[next1]-d1pi2[alone1])  )

        # same for T2
        prev2 = (alone2 - 1) % 3
        next2 = (alone2 + 1) % 3

        t3 = pv2[prev2] + (pv2[alone2]-pv2[prev2]) * ( d2pi1[prev2] / (d2pi1[prev2]-d2pi1[alone2])  )
        t4 = pv2[next2] + (pv2[alone2]-pv2[next2]) * ( d2pi1[next2] / (d2pi1[next2]-d2pi1[alone2])  )

        # sort ts and check if the sorted intersections overlap
        if t2 < t3 or t4 < t1:
            print("?????????????????keine Überlappung????????????????")
            return False 
        
        else:
            print("!!!!!!!!!!!!!!!!Überlappung!!!!!!!!!!!!!!!!!!!!!!!")
            return True 

        pass

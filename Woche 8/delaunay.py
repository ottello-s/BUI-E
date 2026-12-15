from scipy.spatial import Delaunay
import numpy as np
points = np.random.rand(30, 2) # 30 zufällige Punkte im 2D
tri = Delaunay(points)
print(tri.simplices) # Indizes der Dreiecke



#pv1 = T1 @ D
# #np.array([np.dot(n2, v) + d2 for v in T1])

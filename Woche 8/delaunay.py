from scipy.spatial import Delaunay
import numpy as np
points = np.random.rand(30, 2) # 30 zufällige Punkte im 2D
tri = Delaunay(points)
print(tri.simplices) # Indizes der Dreiecke
from scipy.spatial import ConvexHull
import numpy as np


points = np.random.rand(30, 2)
hull = ConvexHull(points)
print(hull.vertices)
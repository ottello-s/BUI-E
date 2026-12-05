from Brep import Brep
from pprint import pprint

bunny: Brep = Brep.from_STL("Woche7/quader.stl")

bunny.show()
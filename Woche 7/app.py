from Brep import Brep
from pprint import pprint

#quader: Brep = Brep.from_STL("quader.stl")
quader: Brep = Brep.create_cuboid(mitte=[0,0,0],länge=1)

#pprint(quader)
quader.show()
#quader.to_STL("demofile.txt")

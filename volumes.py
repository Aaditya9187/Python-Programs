## volume.py  volume calculations with torus
# Author:
# Date:
# There are libraries of common function, for example a maths library
# that has functions such as sine, cosine, logs, etc.
# There ARE syntax and sematic errors in this program as given!
from math import pi   # use the value of pi difined in the maths library
def main():
      radius = input("Enter the radius: ")
      height = input("Enter the height: ")
      conevol = 1/3*pi*radius*2*height   # cone volume
      cylvol = pi*radius**2*height        # cylinder volume
      spherevol = 3/4*pi*r**3        # sphere volume
      print ('The volume of a cone: ',conevol)
      print ("The volume of a cylinder: ",cylvol)
      print ("The volume of a sphere: ",sphere)


'''
 *****************************************************************************
 **
 ** Example 1 of Classes
 **
 *****************************************************************************
'''



class Point:
    None


class Butterfly:
    #The Butterfly class is intialized like this with a method

    def fly(self,Target):
        """Moves the butterfly"""
        self.x = Target.x
        self.y = Target.y



#---------------User Code:------------
d=Point()

#Adds atrributes to D if not already defined 
d.x = 0 
d.y = 100


helen = Butterfly()

#Calls Fly method and assigned attributes to Point class 
helen.fly(d)


'''
 *****************************************************************************
 **
 ** Example 2
 **
 *****************************************************************************
'''



class Point:
    def __init__(self):
        self.x = float("-inf")
        self.y = 420


class Butterfly:
    #The Butterfly class is intialized like this with a method

    def fly(self,Target):
       
        x=Point()

        #Assert checks to make sure code is used right 
        assert type(Target) == type(x)

        """Moves the butterfly"""
        self.x = Target.x
        self.y = Target.y



#---------------User Code:------------
d=Point()

#Adds atrributes to D if not already defined 
d.x = 0 
d.y = 100


helen = Butterfly()

#Calls Fly method and assigned attributes to Point class 
helen.fly(d)




'''
 *****************************************************************************
 **
 ** Example 3
 **
 *****************************************************************************
'''

import math

class Point:
    #These two paramaters set ups defaults if the x and y is not defined
    def __init__(self, x = float("-inf"), y = 420):
        self.x = x
        self.y = y


class Butterfly:
    #The Butterfly class is intialized like this with a method

    #BY DEFAULT METHOD, SETS UP A BY DEFAULT FOR WHEN AN INSTANCE IS CREATED WITH DEFAULTS
    def __init__(self, x = 0, y = 420):
        self.x = x
        self.y = y
        self.color = "blue"

    #Returns default (Blue) if not defined (Generally used for neatness and etique)
    def get_color(self):
        return self.color
    

    #C is the color attribute/ argument that the user has passed to be the chosen color
    def set_color(self, c):
        self.color = c

    def fly(self,Target):
       
        x=Point()

        #Assert checks to make sure code is used right 
        assert type(Target) == type(x)

        """Moves the butterfly"""
        self.x = Target.x
        self.y = Target.y



#---------------User Code:------------
d=Point()

Bob = Butterfly()


#Calls Fly method and assigned attributes to Point class
helen = Butterfly(100, math.pi) 
helen.fly(d)


#"Impolite Code"
Bob.color = "red"
Bob.set_color("red")
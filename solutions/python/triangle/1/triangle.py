def equilateral(sides):
    if 0 in sides:
        return False
    if (sides[0]+ sides[1] >= sides[2]) and (sides[1] + sides[2] >= sides[0]) and (sides[2] + sides[0] >= sides[1]):
         if sides[0] == sides[1] and sides[1] == sides[2] and sides[2] == sides[0]:
             return True
    return False


def isosceles(sides):
    if 0 in sides:
        return False
    if (sides[0]+ sides[1] >= sides[2]) and (sides[1] + sides[2] >= sides[0]) and (sides[2] + sides[0] >= sides[1]):
        if sides[0] == sides[1] or sides[1] == sides[2] or sides[2] == sides[0]:
            return True
    return False


def scalene(sides):
    if 0 in sides:
        return False
    if (sides[0]+ sides[1] >= sides[2]) and (sides[1] + sides[2] >= sides[0]) and (sides[2] + sides[0] >= sides[1]):
        return not isosceles(sides)
    return False

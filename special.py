class point():
    def __init__(self,x=0,y=0):
        self.x= x
        self.y= y
    def __str__(self):
        return "({0},{1})".format(self.x,self.y)
    def __lt__(self,other):
        if self.x<other.x and self.y<other.y:
            return "first object is lesser than the second object"
        else:
            return "second object is less than the first object"
p1=point(4,6)
p2=point(8,9)
p3=point()
print(p1)
print(p2)
print(p3)
print(p1<p2)
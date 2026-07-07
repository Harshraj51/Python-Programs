class calculator:
    def __init__(self,n):
        self.n=n
    def num(self):
        print(self.n)
    def square(self):
        print(self.n*self.n)
    def cube(self):
        print(self.n*self.n*self.n)
    def tesseract(self):
        print(self.n*self.n*self.n*self.n)
 

s=calculator(5)
s.num()
s.square()
s.cube()
s.tesseract()

s=calculator(4)
s.num()
s.square()
s.cube()

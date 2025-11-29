#...............................................................................................

# Hybrid Inheritance

#.................................................................................................

class Student:
    def __init__(self,roll_no,name):
        self.roll_no=roll_no
        self.name=name

class Test(Student):
    def __init__(self, roll_no, name,part1,part2):
        super().__init__(roll_no, name)
        self.part1=part1
        self.part2=part2

class Sports:
    def __init__(self,score):
        self.score=score

class Result(Test,Sports):
   def __init__(self, roll_no, name, part1, part2,score):
       Test.__init__(self,roll_no, name, part1, part2)
       Sports.__init__(self,score)

   def cal(self):
       self.total=self.part1+self.part2+self.score
       print(f""" rollno:{self.roll_no} name:{self.name} part1:{self.part1} 
             part2:{self.part2} score:{self.score}  total:{self.total}
             """)
r=Result(1,'tiger',89,67,78)
r.cal()


#...............................................................................................
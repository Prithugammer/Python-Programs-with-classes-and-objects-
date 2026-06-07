class Students:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    
    def average(self):
        Total = 0 
        count = 0
        for i in range(len(self.marks)):
            Total = Total + self.marks[i]
            count += 1
        return Total/count
        

    def grade(self):
        avg = self.average()
        if avg > 80:
            return 'A'
        elif avg > 64:
            return 'B'
        elif avg > 49:
            return 'C'
        elif avg > 39:
            return 'D'
        else:
            return 'F'

    
    def display(self):
        avg = self.average()
        grades = self.grade()
        print(f'Name : {self.name} ,  Average Marks : {avg}')
        if avg > 40.00:
            print(f'Grade : {grades} , Status : Passed')
        else:
            print(f'Grade : {grades} , Status : Failed ')

("Aarav",  [78, 85, 60, 90, 72]), 
("Sita",   [45, 50, 38, 60, 55]), 
("Bishal", [30, 25, 40, 35, 28]), 
("Priya",  [90, 88, 95, 92, 87]),

s1 = Students('Aarav',[78,85,60,90,72])
s2 = Students('Sita',[45,50,38,60,55])
s3 = Students('Bishal',[30,25,40,35,28])
s4 = Students('Priya',[90,88,95,92,87])

s1.display()
s2.display()
s3.display()
s4.display()





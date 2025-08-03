class Person:
    def __init__(self , name):
        self.name = name
        print(f"{self.name} is created.")

    def __del__(self):
        print(f"{self.name} is destroyed!!!")
    
p1 = Person("Alien")
del p1

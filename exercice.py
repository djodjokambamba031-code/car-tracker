class Person:
    def __init__(self,name):
        self.name=name
        print("Object created")
    def __del__(self):
        print("Object destroyed")

mybj=Person("djikong")
print(mybj.__del__())

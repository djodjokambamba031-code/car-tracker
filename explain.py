class Person:
    def __init__(self, age):
        self._age =  age        # Private - Protected

    #Getter Method 
    def get_age(self):
        return self._age

    
    # Setter Method
    def set_age(self, Value):
        if Value < 0:
            return ValueError("Age cannot be negative")
        else:
            self._age = Value


obj=Person(20)
p=obj.get_age()


obj.set_age(5)
y=obj.get_age()
print(y)

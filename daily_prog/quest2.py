class Employeeclass():
    def __init__(self,full_name,address,salary):
        self.full_name=full_name
        self.address=address
        self.salary=salary

    def getdetails(self):
        return f"Name: {self.full_name} Adress:{self.address} Salary :{self.salary}"
class Developperclass(Employeeclass):
    def __init__(self, full_name, address, salary,program_lang):
        self.program_lang=program_lang
        super().__init__(full_name, address, salary)
    def getdetails(self):
        return f"{super().getdetails()},Prog_language: {self.program_lang}"


my_object=Developperclass("georges","oystar",3400,"python")
print(my_object.getdetails())
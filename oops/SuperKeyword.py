#use of super keyword
class Company:
    def get_company_name(self):
        print("In parent class cpmpany")
        return 'Google'

class Employee(Company):
    def info(self):
        c_name = super().get_company_name()
        print("Omkar works at",c_name)


#crating objet of child class
emp = Employee()
emp.info()

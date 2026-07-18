class Employee():
    def __init__(self):
        print("Employee creator")
    def __del__(self):
        print("Destructor called")
def createObj():
   print("Making object")
   Obj = Employee()
   print("Function ends")
   return(Obj)
print("Calling the create Obj function")
obj = createObj()
print("Program ends")
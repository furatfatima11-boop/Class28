class IOString():
    def __init__(self):
        self.str1 = ""
    def getString(self):
        self.str1 = input("Enter a string:")
    def printString(self):
        print("The result is:",self.str1.upper())
result = IOString()
result.getString()
result.printString()
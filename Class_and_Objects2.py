class Calculator:
    def __init__(self, num1):
        self.att1 = num1
        self.att2 = None

    def add(self, num2: int):
        self.att2 = num2
        print(f"Adding the two numbers {self.att1} and {self.att2}")
        return self.att1 + self.att2


calc_obj = Calculator(num1=50)
sum = calc_obj.add(num2=75)
print("The sum is ", sum, )
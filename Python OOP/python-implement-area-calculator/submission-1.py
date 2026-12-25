import math

class AreaCalc:
    def calculate(self,length, width = 0):
        if width == 0:
            return round(math.pi * pow(length,2),2)
        
        return length * width
    

    
# Don't modify the following code
calc = AreaCalc()
print(calc.calculate(5))    
print(calc.calculate(4, 6))

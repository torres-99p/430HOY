class calculadora:
  def __init__(self, num1, num2):
    self.num1 = num1
    self.num2 = num2

  def add(self):
    return self.num1 + self.num2
  
  num1 = float(input("Ingresa primer numero "))
  num2 = float(input("Ingresa segundo numero "))
  
  calc = calculadora 
  print(calc.add(num1,num2))

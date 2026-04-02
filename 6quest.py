import math
degrees=float(input("Введите количество градусов: "))
rad=math.radians(degrees)
decision=math.sin(rad)+math.cos(rad)+math.tan(rad)**2
print("Значение тригонометрического уравнения равно ",decision)
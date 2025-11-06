import math

height = float(input("Введите высоту: "))
height_up = math.ceil(height)
height_down = math.floor(height)

print("Высота вверх:", height_up, "см\nВысота вниз:", height_down, "см")
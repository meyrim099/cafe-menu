from models import Dish

dish1 = Dish("Salad", 1500, 250)
dish2 = Dish("Burger", 2500, 400)

assert dish1.is_light() == True
assert dish2.is_light() == False

print("Барлық тест сәтті өтті!")
import shop
import menu

strength = 34
counter = 0

strength, counter = shop.LearningAcademy(strength, counter)
print("Nu är min strength", strength, counter)

menu.Menu()

strength, counter = shop.LearningAcademy(strength, counter)
print("Nu är min strength", strength)
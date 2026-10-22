import shop
import menu
strength = 34
counter = 0
strenght, counter = shop.LearningAcademy(strength, counter)

print("Nu är min strenght", strength, counter)

menu.Menu()

strenght, counter = shop.LearningAcademy(strength, counter)
print("Nu är min strenght", strength)
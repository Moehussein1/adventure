import shop
import menu

strength = 34
counter = 0

print("Välkommen till träningsakademin!")
print("Din styrka är", strength)

choice = menu.Menu()

if choice == "1":
    strength, counter = shop.LearningAcademy(strength, counter)
    print("Du har tränat!")
    print("Din styrka är nu", strength)
    print("Antal träningspass:", counter)
elif choice == "2":
    print("Du avslutade äventyret.")
else:
    print("Det valet finns inte.")
def ft_plant_age():
    s_age = input("Enter plant age in days: ")
    age = int(s_age)
    if age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")

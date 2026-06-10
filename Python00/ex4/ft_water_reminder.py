def ft_water_reminder():
    s_days = input("Days since last watering: ")
    days = int(s_days)
    if days > 2:
        print("Water Plants!")
    else:
        print("Plants are fine")

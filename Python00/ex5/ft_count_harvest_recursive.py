def ft_count_harvest_recursive():
    days_left = int(input("Days until harvest: "))

    def recurse(day):
        if day > days_left:
            print("Harvest time!")
            return
        print("Day", day)
        recurse(day + 1)

    recurse(1)

def ft_count_harvest_iterative():
    s_days_left = input("Days until harvest: ")
    days_left = int(s_days_left)
    days = 1
    while days <= days_left:
        print("Day", days)
        days = days + 1
    print("Harvest time!")

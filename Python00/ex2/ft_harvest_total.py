def ft_harvest_total():
    s_day_1 = input("Day 1 harvest: ")
    s_day_2 = input("Day 2 harvest: ")
    s_day_3 = input("Day 3 harvest: ")
    n_day_1 = int(s_day_1)
    n_day_2 = int(s_day_2)
    n_day_3 = int(s_day_3)
    total = n_day_1 + n_day_2 + n_day_3
    print("Total harvest:", total)

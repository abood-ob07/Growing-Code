def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def helper(x):
        if x > days:
            print("Harvest time!")
            return
        else:
            print("Day ", x)
            helper(x + 1)
    helper(1)

def add_two_numbers() -> int:
    my_input = input()

    my_list = my_input.split(",")
    sum = 0
    for i in range(len(my_list)):
        sum += int(my_list[i])

    return sum



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())

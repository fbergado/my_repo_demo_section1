
def sum_list(numbers):
    """
    finds sum of list
    """
    total = 0
    for n in numbers:
        total += n

    return total


def day_counter(name, times):
    """
    uses name and number to count days (like if youre stranded on an island or something idk)
    """
    for i in range(times):
        print("hello " + name +" this is day" + str(i + 1))

#testing
nums = [2, 9, 3, 4.5, 12]
print("sum is", sum_list(nums))
nums = [0, 10, 100, 10000, 10000]
print("sum is", sum_list(nums))
nums = [0.5, 0.2, 0.67, 0.11, 0.004]
print("sum is", sum_list(nums))

day_counter("flo", 6)
day_counter("clare", 9)
day_counter("kate", 12)


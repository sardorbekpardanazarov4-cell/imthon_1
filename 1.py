
def sum_numbers(lst):
    total = 0
    for item in lst:
        
        if isinstance(item, (int, float)) and not isinstance(item, bool):
            total += item
    return total



numbers = [1, 2, "13", "4", "645"]
print(sum_numbers(numbers))  

numbers = [True, False, "123", "75"]
print(sum_numbers(numbers))  

numbers = [1, 2, 3, 4, 5, True]
print(sum_numbers(numbers))  






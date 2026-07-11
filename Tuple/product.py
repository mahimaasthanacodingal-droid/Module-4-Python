def calculate_product(numbers):
    """
    Calculates the product of all numbers in a tuple using a loop.
    """
    product = 1
    for num in numbers:
        product *= num
    return product

my_tuple = (1, 2, 3, 4, 5)
total_product = calculate_product(my_tuple)
print(f"The tuple is: {my_tuple}")
print(f"The product is: {total_product}")

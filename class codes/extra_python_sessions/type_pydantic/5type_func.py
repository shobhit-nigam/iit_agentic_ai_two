def get_even_numbers(numbers: list[int]) -> list[int]:

    result = []

    for number in numbers:
        if number % 2 == 0:
            result.append(number)

    return result


print(get_even_numbers([1, 2, 3, 4, 5, 6]))
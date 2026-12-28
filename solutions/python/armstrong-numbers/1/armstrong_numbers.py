def is_armstrong_number(number):
    digit_length = len(str(number))
    temp_number = number
    armstrong_number = 0
    while temp_number > 0:
        single_digit = temp_number % 10
        armstrong_number += single_digit ** digit_length
        temp_number //= 10
    return armstrong_number == number
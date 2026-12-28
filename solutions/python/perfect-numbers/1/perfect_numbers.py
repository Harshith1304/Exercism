def classify(number):
    if number <1:
        raise ValueError("Classification is only possible for positive integers.")
    factors = []
    for i in range(1,number):
        if number % i == 0:
            factors.append(i)
    factors_sum = sum(factors)
    if factors_sum == number:
        return "perfect"
    if number < factors_sum:
        return "abundant"
    else:
        return "deficient"
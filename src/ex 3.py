# 3.Write a program using a dictionary containing keys starting from 1 and values​​containing prime numbers less than a value N.
try:
    N = int(input("Nhập một số nguyên N: "))
    prime_dict = {}
    key_index = 1
    for number in range(2, N):
        is_prime = True
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            prime_dict[key_index] = number
            key_index += 1
    print(f"\nDictionary các số nguyên tố nhỏ hơn {N} là:")
    print(prime_dict)
except ValueError:
    print("Lỗi: Vui lòng chỉ nhập số nguyên.")
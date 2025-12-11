def reverse_bits(n, bit_size=32):
    result = 0
    for _ in range(bit_size):
        result <<= 1
        result |= n & 1
        n >>= 1
    return result

n = 13
reversed_n = reverse_bits(n, 8)
print(bin(reversed_n))
print(reversed_n)

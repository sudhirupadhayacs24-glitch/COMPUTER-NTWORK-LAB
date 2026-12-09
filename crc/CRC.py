
def xor(a, b):
    result = []

    for i in range(1, len(b)):
        if a[i] == b[i]:
            result.append('0')
        else:
            result.append('1')

    return ''.join(result)


def mod2div(dividend, divisor):
    pick = len(divisor)
    tmp = dividend[0:pick]

    while pick < len(dividend):
        if tmp[0] == '1':
            tmp = xor(divisor, tmp) + dividend[pick]
        else:
            tmp = xor('0' * pick, tmp) + dividend[pick]

        pick += 1

    if tmp[0] == '1':
        tmp = xor(divisor, tmp)
    else:
        tmp = xor('0' * pick, tmp)

    return tmp


def encodeData(data, key):
    appended_data = data + '0' * (len(key) - 1)
    remainder = mod2div(appended_data, key)
    codeword = data + remainder

    print("Data:", data)
    print("Divisor:", key)
    print("CRC Remainder:", remainder)
    print("Transmitted Codeword:", codeword)


def receiver(codeword, key):
    remainder = mod2div(codeword, key)

    print("Received Codeword:", codeword)
    print("Remainder at Receiver:", remainder)

    if '1' in remainder:
        print("Result: Error detected")
    else:
        print("Result: No error detected")


# Main program
data = input("Enter the data bits: ")
key = input("Enter the divisor bits: ")

if (
    not data
    or not key
    or any(bit not in '01' for bit in data + key)
    or len(key) < 2
):
    print("Enter valid binary data and a divisor of at least 2 bits.")
else:
    appended_data = data + '0' * (len(key) - 1)
    remainder = mod2div(appended_data, key)
    codeword = data + remainder

    print("\n--- CRC Sender ---")
    print("Data:", data)
    print("Divisor:", key)
    print("CRC Remainder:", remainder)
    print("Transmitted Codeword:", codeword)

    print("\n--- CRC Receiver ---")
    receiver(codeword, key)

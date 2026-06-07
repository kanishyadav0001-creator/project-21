def btod(binary_str):
    decimal = 0

    binary_str = binary_str[::-1]
    
    for i in range(len(binary_str)):
        if binary_str[i] == '1':
            decimal += 2**i
            
    return decimal

# To match your project requirements:
user_input = input("Enter your Binary: ")
print("Decimal :", btod(user_input))
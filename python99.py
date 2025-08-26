class RomanNumeralConverter:
    def __init__(self):
        self.roman_map = {1: 'I', 4: 'IV', 5: 'V', 9: 'IX', 10: 'X', 40: 'XL', 50: 'L', 90: 'XC', 100: 'C', 400: 'XD', 500: 'D', 900: 'CM', 1000: 'M'}
        self.integers = sorted(self.roman_map, reverse=True)

    def to_roman(self, num):
        if not isinstance(num, int):
            return "Error: Input must be an integer."
        if num <= 0 or num > 3999:
            return "Error: Input must be between 1 and 3999 (inclusive)."
        result = ""
        i = 0
        while num != 0:
            if self.integers[i] <= num:
                result += self.roman_map[self.integers[i]]
                num -= self.integers[i]
            else:
                i += 1
        return result

converter = RomanNumeralConverter()

while True:
    try:
        user_input = input("Enter an integer between 1 and 3999 (or type 'quit' to exit): ")
        if user_input.lower() == 'quit':
            break
        num = int(user_input)
        roman_numeral = converter.to_roman(num)
        print(f"The Roman numeral for {num} is: {roman_numeral}")
    except ValueError:
        print("Invalid input. Please enter an integer or 'quit'.")
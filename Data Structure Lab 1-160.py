# -*- coding: utf-8 -*-
"""
Created on Sat Apr 18 19:32:14 2026

@author: HP
"""

# ============================================================
# Python Exercises - Solutions
# ============================================================

# -----------------------------------------------------------
# 1. Print "Hello World"
# -----------------------------------------------------------
def exercise_1():
    print("Hello World")

# -----------------------------------------------------------
# 2. Take name input and print greeting
# -----------------------------------------------------------
def exercise_2():
    name = input("Enter your name: ")
    print(f"Hello, {name}! Nice to meet you.")

# -----------------------------------------------------------
# 3. Add two numbers
# -----------------------------------------------------------
def exercise_3():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Sum = {a + b}")

# -----------------------------------------------------------
# 4. Swap two numbers
# -----------------------------------------------------------
def exercise_4():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Before swap: a = {a}, b = {b}")
    a, b = b, a
    print(f"After swap:  a = {a}, b = {b}")

# -----------------------------------------------------------
# 5. Convert Celsius to Fahrenheit
# -----------------------------------------------------------
def exercise_5():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit}°F")

# -----------------------------------------------------------
# 6. Convert km to miles
# -----------------------------------------------------------
def exercise_6():
    km = float(input("Enter distance in kilometres: "))
    miles = km * 0.621371
    print(f"{km} km = {miles:.4f} miles")

# -----------------------------------------------------------
# 7. Find square and cube of a number
# -----------------------------------------------------------
def exercise_7():
    n = float(input("Enter a number: "))
    print(f"Square of {n} = {n ** 2}")
    print(f"Cube   of {n} = {n ** 3}")

# -----------------------------------------------------------
# 8. Calculate simple interest
# -----------------------------------------------------------
def exercise_8():
    principal = float(input("Enter principal amount: "))
    rate      = float(input("Enter annual interest rate (%): "))
    time      = float(input("Enter time (years): "))
    si = (principal * rate * time) / 100
    print(f"Simple Interest = {si:.2f}")

# -----------------------------------------------------------
# 9. Calculate compound interest
# -----------------------------------------------------------
def exercise_9():
    principal = float(input("Enter principal amount: "))
    rate      = float(input("Enter annual interest rate (%): "))
    time      = float(input("Enter time (years): "))
    n         = float(input("Enter number of times interest compounds per year: "))
    amount = principal * (1 + rate / (n * 100)) ** (n * time)
    ci = amount - principal
    print(f"Compound Interest = {ci:.2f}")
    print(f"Total Amount      = {amount:.2f}")

# -----------------------------------------------------------
# 10. Find area of circle / rectangle / triangle
# -----------------------------------------------------------
import math

def exercise_10():
    print("Choose shape: 1) Circle  2) Rectangle  3) Triangle")
    choice = input("Enter choice (1/2/3): ")
    if choice == "1":
        r = float(input("Enter radius: "))
        print(f"Area of circle = {math.pi * r ** 2:.4f}")
    elif choice == "2":
        l = float(input("Enter length: "))
        w = float(input("Enter width: "))
        print(f"Area of rectangle = {l * w}")
    elif choice == "3":
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print(f"Area of triangle = {0.5 * b * h}")
    else:
        print("Invalid choice.")

# -----------------------------------------------------------
# 11. Check even or odd
# -----------------------------------------------------------
def exercise_11():
    n = int(input("Enter an integer: "))
    if n % 2 == 0:
        print(f"{n} is Even")
    else:
        print(f"{n} is Odd")

# -----------------------------------------------------------
# 12. Find largest of two numbers
# -----------------------------------------------------------
def exercise_12():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if a > b:
        print(f"{a} is the largest.")
    elif b > a:
        print(f"{b} is the largest.")
    else:
        print("Both numbers are equal.")

# -----------------------------------------------------------
# 13. Find largest of three numbers
# -----------------------------------------------------------
def exercise_13():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))
    largest = max(a, b, c)
    print(f"The largest number is {largest}.")

# -----------------------------------------------------------
# 14. Check positive / negative / zero
# -----------------------------------------------------------
def exercise_14():
    n = float(input("Enter a number: "))
    if n > 0:
        print(f"{n} is Positive")
    elif n < 0:
        print(f"{n} is Negative")
    else:
        print("The number is Zero")

# -----------------------------------------------------------
# 15. Convert seconds into hours / minutes / seconds
# -----------------------------------------------------------
def exercise_15():
    total_seconds = int(input("Enter total seconds: "))
    hours   = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    print(f"{total_seconds} seconds = {hours}h {minutes}m {seconds}s")


# ============================================================
# Run all exercises (demos with hardcoded values shown below)
# ============================================================
if __name__ == "__main__":
    print("=" * 40)
    print("Exercise 1:"); exercise_1()

    print("\nExercise 5 (demo - 100°C to °F):")
    print(f"100°C = {(100 * 9/5) + 32}°F")

    print("\nExercise 6 (demo - 10 km to miles):")
    print(f"10 km = {10 * 0.621371:.4f} miles")

    print("\nExercise 7 (demo - square & cube of 4):")
    print(f"Square = {4**2}, Cube = {4**3}")

    print("\nExercise 8 (demo - SI: P=1000, R=5%, T=2yr):")
    print(f"Simple Interest = {(1000*5*2)/100:.2f}")

    print("\nExercise 9 (demo - CI: P=1000, R=5%, T=2yr, n=12):")
    amt = 1000 * (1 + 5/(12*100))**(12*2)
    print(f"Compound Interest = {amt - 1000:.2f}, Amount = {amt:.2f}")

    print("\nExercise 11 (demo - 7):")
    print("7 is", "Even" if 7 % 2 == 0 else "Odd")

    print("\nExercise 13 (demo - largest of 3, 9, 5):")
    print(f"Largest = {max(3, 9, 5)}")

    print("\nExercise 14 (demo - -4):")
    print("-4 is", "Positive" if -4 > 0 else ("Negative" if -4 < 0 else "Zero"))

    print("\nExercise 15 (demo - 3661 seconds):")
    h, m, s = 3661//3600, (3661%3600)//60, 3661%60
    print(f"3661 seconds = {h}h {m}m {s}s")
    
    
    # ============================================================
# Python Exercises 16–18
# ============================================================

# -----------------------------------------------------------
# 16. Print numbers 1–100
# -----------------------------------------------------------
def exercise_16():
    for i in range(1, 101):
        print(i, end=" ")
    print()  # newline at end

# -----------------------------------------------------------
# 17. Print even numbers up to N
# -----------------------------------------------------------
def exercise_17():
    n = int(input("Enter N: "))
    print(f"Even numbers from 1 to {n}:")
    for i in range(2, n + 1, 2):
        print(i, end=" ")
    print()

# -----------------------------------------------------------
# 18. Print multiplication table of a number
# -----------------------------------------------------------
def exercise_18():
    n = int(input("Enter a number: "))
    print(f"\nMultiplication Table of {n}:")
    print("-" * 20)
    for i in range(1, 11):
        print(f"  {n} x {i:2} = {n * i}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 40)
    print("Exercise 16 – Numbers 1 to 100:")
    exercise_16()

    print("\nExercise 17 – Even numbers up to 20:")
    for i in range(2, 21, 2):
        print(i, end=" ")
    print()

    print("\nExercise 18 – Multiplication table of 7:")
    for i in range(1, 11):
        print(f"  7 x {i:2} = {7 * i}")
        
        
        # ============================================================
# Python Exercises 19–35
# ============================================================
import math
import random

# -----------------------------------------------------------
# 19. Find sum of first N natural numbers
# -----------------------------------------------------------
def exercise_19():
    n = int(input("Enter N: "))
    total = n * (n + 1) // 2          # formula method
    print(f"Sum of first {n} natural numbers = {total}")

# -----------------------------------------------------------
# 20. Find factorial using loop
# -----------------------------------------------------------
def exercise_20():
    n = int(input("Enter a number: "))
    result = 1
    for i in range(2, n + 1):
        result *= i
    print(f"{n}! = {result}")

# -----------------------------------------------------------
# 21. Generate Fibonacci series
# -----------------------------------------------------------
def exercise_21():
    n = int(input("How many terms? "))
    a, b = 0, 1
    print("Fibonacci series:", end=" ")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

# -----------------------------------------------------------
# 22. Reverse a number
# -----------------------------------------------------------
def exercise_22():
    n = input("Enter a number: ")
    print(f"Reversed: {n[::-1]}")

# -----------------------------------------------------------
# 23. Count digits in a number
# -----------------------------------------------------------
def exercise_23():
    n = input("Enter a number: ")
    count = sum(1 for ch in n if ch.isdigit())
    print(f"Number of digits in {n} = {count}")

# -----------------------------------------------------------
# 24. Sum of digits
# -----------------------------------------------------------
def exercise_24():
    n = input("Enter a number: ")
    total = sum(int(ch) for ch in n if ch.isdigit())
    print(f"Sum of digits of {n} = {total}")

# -----------------------------------------------------------
# 25. Check palindrome number
# -----------------------------------------------------------
def exercise_25():
    n = input("Enter a number: ")
    if n == n[::-1]:
        print(f"{n} is a Palindrome")
    else:
        print(f"{n} is NOT a Palindrome")

# -----------------------------------------------------------
# 26. Check Armstrong number
# -----------------------------------------------------------
def exercise_26():
    n = input("Enter a number: ")
    digits = len(n)
    total = sum(int(ch) ** digits for ch in n)
    if total == int(n):
        print(f"{n} is an Armstrong number")
    else:
        print(f"{n} is NOT an Armstrong number")

# -----------------------------------------------------------
# 27. Check prime number
# -----------------------------------------------------------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def exercise_27():
    n = int(input("Enter a number: "))
    if is_prime(n):
        print(f"{n} is a Prime number")
    else:
        print(f"{n} is NOT a Prime number")

# -----------------------------------------------------------
# 28. Print all primes in a range
# -----------------------------------------------------------
def exercise_28():
    start = int(input("Enter start of range: "))
    end   = int(input("Enter end of range: "))
    primes = [n for n in range(start, end + 1) if is_prime(n)]
    print(f"Primes between {start} and {end}:")
    print(*primes)

# -----------------------------------------------------------
# 29. Find GCD and LCM
# -----------------------------------------------------------
def exercise_29():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    gcd = math.gcd(a, b)
    lcm = abs(a * b) // gcd
    print(f"GCD of {a} and {b} = {gcd}")
    print(f"LCM of {a} and {b} = {lcm}")

# -----------------------------------------------------------
# 30. Print star patterns (* pyramid, triangle)
# -----------------------------------------------------------
def exercise_30():
    n = int(input("Enter number of rows: "))

    print("\n--- Right-angle Triangle ---")
    for i in range(1, n + 1):
        print("* " * i)

    print("\n--- Pyramid ---")
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)

    print("\n--- Inverted Triangle ---")
    for i in range(n, 0, -1):
        print("* " * i)

# -----------------------------------------------------------
# 31. Guess the number game
# -----------------------------------------------------------
def exercise_31():
    secret = random.randint(1, 100)
    attempts = 0
    print("Guess the number between 1 and 100!")
    while True:
        guess = int(input("Your guess: "))
        attempts += 1
        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! You got it in {attempts} attempt(s).")
            break

# -----------------------------------------------------------
# 32. Print ASCII values
# -----------------------------------------------------------
def exercise_32():
    text = input("Enter a character or string: ")
    for ch in text:
        print(f"'{ch}' → ASCII {ord(ch)}")

# -----------------------------------------------------------
# 33. Print powers of 2 up to N
# -----------------------------------------------------------
def exercise_33():
    n = int(input("Enter N: "))
    print(f"Powers of 2 up to 2^{n}:")
    for i in range(n + 1):
        print(f"  2^{i} = {2 ** i}")

# -----------------------------------------------------------
# 34. Find largest digit in a number
# -----------------------------------------------------------
def exercise_34():
    n = input("Enter a number: ")
    largest = max(int(ch) for ch in n if ch.isdigit())
    print(f"Largest digit in {n} = {largest}")

# -----------------------------------------------------------
# 35. Count vowels and consonants
# -----------------------------------------------------------
def exercise_35():
    text = input("Enter a string: ").lower()
    vowels     = sum(1 for ch in text if ch in "aeiou")
    consonants = sum(1 for ch in text if ch.isalpha() and ch not in "aeiou")
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")


# ============================================================
# Demo (no input required)
# ============================================================
if __name__ == "__main__":

    print("=" * 45)

    # 19
    n = 10
    print(f"19. Sum of first {n} natural numbers = {n*(n+1)//2}")

    # 20
    n = 6
    f = 1
    for i in range(2, n+1): f *= i
    print(f"20. {n}! = {f}")

    # 21
    print("21. Fibonacci (8 terms):", end=" ")
    a, b = 0, 1
    for _ in range(8):
        print(a, end=" "); a, b = b, a+b
    print()

    # 22
    n = "12345"
    print(f"22. Reverse of {n} = {n[::-1]}")

    # 23
    n = "4057"
    print(f"23. Digits in {n} = {len(n)}")

    # 24
    print(f"24. Sum of digits of {n} = {sum(int(c) for c in n)}")

    # 25
    n = "121"
    print(f"25. {n} palindrome? {'Yes' if n == n[::-1] else 'No'}")

    # 26
    n = 153
    d = len(str(n))
    print(f"26. {n} Armstrong? {'Yes' if sum(int(c)**d for c in str(n)) == n else 'No'}")

    # 27
    print(f"27. 17 prime? {'Yes' if is_prime(17) else 'No'}")

    # 28
    print(f"28. Primes 1–30: {[x for x in range(1,31) if is_prime(x)]}")

    # 29
    a, b = 12, 18
    g = math.gcd(a, b)
    print(f"29. GCD({a},{b})={g}, LCM={abs(a*b)//g}")

    # 30
    print("30. Star pyramid (4 rows):")
    rows = 4
    for i in range(1, rows+1):
        print(" "*(rows-i) + "* "*i)

    # 32
    print("32. ASCII of 'A','B','C':", [(c, ord(c)) for c in "ABC"])

    # 33
    print("33. Powers of 2 up to 2^5:", [2**i for i in range(6)])

    # 34
    n = "394716"
    print(f"34. Largest digit in {n} = {max(n)}")

    # 35
    text = "Hello World"
    v = sum(1 for c in text.lower() if c in "aeiou")
    co = sum(1 for c in text.lower() if c.isalpha() and c not in "aeiou")
    print(f"35. '{text}' → Vowels={v}, Consonants={co}")
    
    # ============================================================
# Python Exercises 36–38
# ============================================================

# -----------------------------------------------------------
# 36. Reverse a string
# -----------------------------------------------------------
def exercise_36():
    text = input("Enter a string: ")
    print(f"Reversed: {text[::-1]}")

# -----------------------------------------------------------
# 37. Check palindrome string
# -----------------------------------------------------------
def exercise_37():
    text = input("Enter a string: ").lower().replace(" ", "")
    if text == text[::-1]:
        print(f'"{text}" is a Palindrome')
    else:
        print(f'"{text}" is NOT a Palindrome')

# -----------------------------------------------------------
# 38. Count vowels
# -----------------------------------------------------------
def exercise_38():
    text = input("Enter a string: ").lower()
    vowels = [ch for ch in text if ch in "aeiou"]
    print(f"Vowels found: {vowels}")
    print(f"Total vowels: {len(vowels)}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 40)

    # 36
    s = "Hello World"
    print(f"36. Reverse of '{s}' = '{s[::-1]}'")

    # 37
    for word in ["racecar", "madam", "python", "level"]:
        w = word.lower()
        result = "Palindrome ✓" if w == w[::-1] else "Not a Palindrome ✗"
        print(f"37. '{word}' → {result}")

    # 38
    s = "Programming in Python"
    vowels = [ch for ch in s.lower() if ch in "aeiou"]
    print(f"38. Vowels in '{s}':")
    print(f"    Found : {vowels}")
    print(f"    Count : {len(vowels)}")
    
    
    # ============================================================
# Python Exercises 39–50
# ============================================================

# -----------------------------------------------------------
# 39. Count frequency of characters
# -----------------------------------------------------------
def exercise_39():
    text = input("Enter a string: ")
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    print("Character frequencies:")
    for ch, count in sorted(freq.items()):
        print(f"  '{ch}' : {count}")

# -----------------------------------------------------------
# 40. Remove spaces from string
# -----------------------------------------------------------
def exercise_40():
    text = input("Enter a string: ")
    print(f"Without spaces: '{text.replace(' ', '')}'")

# -----------------------------------------------------------
# 41. Convert to uppercase / lowercase
# -----------------------------------------------------------
def exercise_41():
    text = input("Enter a string: ")
    print(f"Uppercase : {text.upper()}")
    print(f"Lowercase : {text.lower()}")

# -----------------------------------------------------------
# 42. Replace word in string
# -----------------------------------------------------------
def exercise_42():
    text    = input("Enter a string: ")
    old     = input("Word to replace: ")
    new     = input("Replace with: ")
    result  = text.replace(old, new)
    print(f"Result: {result}")

# -----------------------------------------------------------
# 43. Check anagram
# -----------------------------------------------------------
def exercise_43():
    a = input("Enter first string: ").lower().replace(" ", "")
    b = input("Enter second string: ").lower().replace(" ", "")
    if sorted(a) == sorted(b):
        print(f'"{a}" and "{b}" ARE anagrams')
    else:
        print(f'"{a}" and "{b}" are NOT anagrams')

# -----------------------------------------------------------
# 44. Find longest word in sentence
# -----------------------------------------------------------
def exercise_44():
    sentence = input("Enter a sentence: ")
    words    = sentence.split()
    longest  = max(words, key=len)
    print(f"Longest word: '{longest}' ({len(longest)} characters)")

# -----------------------------------------------------------
# 45. Count words in sentence
# -----------------------------------------------------------
def exercise_45():
    sentence = input("Enter a sentence: ")
    words    = sentence.split()
    print(f"Word count: {len(words)}")

# -----------------------------------------------------------
# 46. Remove duplicate characters
# -----------------------------------------------------------
def exercise_46():
    text   = input("Enter a string: ")
    seen   = set()
    result = ""
    for ch in text:
        if ch not in seen:
            result += ch
            seen.add(ch)
    print(f"Without duplicates: '{result}'")

# -----------------------------------------------------------
# 47. Sort characters alphabetically
# -----------------------------------------------------------
def exercise_47():
    text   = input("Enter a string: ")
    sorted_text = "".join(sorted(text))
    print(f"Sorted: '{sorted_text}'")

# -----------------------------------------------------------
# 48. Split and join string
# -----------------------------------------------------------
def exercise_48():
    text  = input("Enter a sentence: ")
    words = text.split()
    print(f"Split  : {words}")
    joined = "-".join(words)
    print(f"Joined : '{joined}'")

# -----------------------------------------------------------
# 49. Find substring
# -----------------------------------------------------------
def exercise_49():
    text = input("Enter a string: ")
    sub  = input("Enter substring to find: ")
    idx  = text.find(sub)
    if idx != -1:
        print(f"'{sub}' found at index {idx}")
    else:
        print(f"'{sub}' not found in the string")

# -----------------------------------------------------------
# 50. Title case converter
# -----------------------------------------------------------
def exercise_50():
    text = input("Enter a string: ")
    print(f"Title case: {text.title()}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 39
    s = "programming"
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    print(f"39. Frequency in '{s}': {dict(sorted(freq.items()))}")

    # 40
    s = "Hello World Python"
    print(f"40. Remove spaces: '{s.replace(' ', '')}'")

    # 41
    s = "Hello World"
    print(f"41. Upper: '{s.upper()}' | Lower: '{s.lower()}'")

    # 42
    s = "I love Java programming"
    print(f"42. Replace 'Java' with 'Python': '{s.replace('Java', 'Python')}'")

    # 43
    pairs = [("listen", "silent"), ("hello", "world")]
    for a, b in pairs:
        result = "Anagram ✓" if sorted(a) == sorted(b) else "Not Anagram ✗"
        print(f"43. '{a}' & '{b}' → {result}")

    # 44
    sentence = "The quick brown fox jumps"
    longest = max(sentence.split(), key=len)
    print(f"44. Longest word in '{sentence}': '{longest}'")

    # 45
    print(f"45. Word count: {len(sentence.split())}")

    # 46
    s = "programming"
    seen, res = set(), ""
    for ch in s:
        if ch not in seen:
            res += ch; seen.add(ch)
    print(f"46. Remove duplicates from '{s}': '{res}'")

    # 47
    s = "python"
    print(f"47. Sort '{s}' alphabetically: '{''.join(sorted(s))}'")

    # 48
    s = "split and join this"
    words = s.split()
    print(f"48. Split: {words}")
    print(f"    Joined with '-': '{'-'.join(words)}'")

    # 49
    s = "Hello Python World"
    sub = "Python"
    print(f"49. '{sub}' in '{s}' at index: {s.find(sub)}")

    # 50
    s = "the quick brown fox"
    print(f"50. Title case: '{s.title()}'")
    
    # ============================================================
# Python Exercises 51–58  (Lists)
# ============================================================

# -----------------------------------------------------------
# 51. Create list and print elements
# -----------------------------------------------------------
def exercise_51():
    my_list = [10, 20, 30, 40, 50]
    print("List:", my_list)
    print("Elements:")
    for item in my_list:
        print(" ", item)

# -----------------------------------------------------------
# 52. Append elements
# -----------------------------------------------------------
def exercise_52():
    my_list = []
    n = int(input("How many elements to add? "))
    for i in range(n):
        val = int(input(f"  Enter element {i+1}: "))
        my_list.append(val)
    print("List after appending:", my_list)

# -----------------------------------------------------------
# 53. Insert at position
# -----------------------------------------------------------
def exercise_53():
    my_list = [1, 2, 3, 4, 5]
    print("Original list:", my_list)
    pos = int(input("Enter position to insert at: "))
    val = int(input("Enter value to insert: "))
    my_list.insert(pos, val)
    print("List after insert:", my_list)

# -----------------------------------------------------------
# 54. Remove element
# -----------------------------------------------------------
def exercise_54():
    my_list = [10, 20, 30, 40, 50]
    print("Original list:", my_list)
    val = int(input("Enter value to remove: "))
    if val in my_list:
        my_list.remove(val)
        print("List after removal:", my_list)
    else:
        print(f"{val} not found in list.")

# -----------------------------------------------------------
# 55. Find max and min
# -----------------------------------------------------------
def exercise_55():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(f"List  : {my_list}")
    print(f"Max   : {max(my_list)}")
    print(f"Min   : {min(my_list)}")

# -----------------------------------------------------------
# 56. Sum of list elements
# -----------------------------------------------------------
def exercise_56():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(f"List : {my_list}")
    print(f"Sum  : {sum(my_list)}")
    print(f"Avg  : {sum(my_list) / len(my_list):.2f}")

# -----------------------------------------------------------
# 57. Sort list ascending / descending
# -----------------------------------------------------------
def exercise_57():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(f"Original   : {my_list}")
    print(f"Ascending  : {sorted(my_list)}")
    print(f"Descending : {sorted(my_list, reverse=True)}")

# -----------------------------------------------------------
# 58. Reverse list
# -----------------------------------------------------------
def exercise_58():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(f"Original : {my_list}")
    my_list.reverse()
    print(f"Reversed : {my_list}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 51
    lst = [10, 20, 30, 40, 50]
    print(f"51. List: {lst}")
    print(f"    Elements: {', '.join(map(str, lst))}")

    # 52
    lst2 = []
    for v in [5, 15, 25]:
        lst2.append(v)
    print(f"\n52. After appending [5,15,25]: {lst2}")

    # 53
    lst3 = [1, 2, 3, 4, 5]
    lst3.insert(2, 99)
    print(f"\n53. Insert 99 at index 2: {lst3}")

    # 54
    lst4 = [10, 20, 30, 40, 50]
    lst4.remove(30)
    print(f"\n54. Remove 30 from [10,20,30,40,50]: {lst4}")

    # 55
    lst5 = [3, 17, 8, 42, 5, 1]
    print(f"\n55. List: {lst5}")
    print(f"    Max = {max(lst5)}, Min = {min(lst5)}")

    # 56
    print(f"\n56. Sum = {sum(lst5)}, Avg = {sum(lst5)/len(lst5):.2f}")

    # 57
    print(f"\n57. Ascending  : {sorted(lst5)}")
    print(f"    Descending : {sorted(lst5, reverse=True)}")

    # 58
    lst6 = [1, 2, 3, 4, 5]
    lst6.reverse()
    print(f"\n58. Reversed [1,2,3,4,5]: {lst6}")
    
    # ============================================================
# Python Exercises 59–65  (Lists continued)
# ============================================================

# -----------------------------------------------------------
# 59. Remove duplicates
# -----------------------------------------------------------
def exercise_59():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    unique = list(dict.fromkeys(my_list))   # preserves order
    print(f"Original : {my_list}")
    print(f"No dupes : {unique}")

# -----------------------------------------------------------
# 60. Merge two lists
# -----------------------------------------------------------
def exercise_60():
    list1 = list(map(int, input("Enter first list  (space-separated): ").split()))
    list2 = list(map(int, input("Enter second list (space-separated): ").split()))
    merged = list1 + list2
    print(f"List 1   : {list1}")
    print(f"List 2   : {list2}")
    print(f"Merged   : {merged}")

# -----------------------------------------------------------
# 61. Find second largest element
# -----------------------------------------------------------
def exercise_61():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    unique_sorted = sorted(set(my_list), reverse=True)
    if len(unique_sorted) >= 2:
        print(f"List            : {my_list}")
        print(f"Second largest  : {unique_sorted[1]}")
    else:
        print("Not enough unique elements.")

# -----------------------------------------------------------
# 62. Count frequency of items
# -----------------------------------------------------------
def exercise_62():
    my_list = input("Enter items separated by spaces: ").split()
    freq = {}
    for item in my_list:
        freq[item] = freq.get(item, 0) + 1
    print("Frequency of each item:")
    for item, count in sorted(freq.items()):
        print(f"  {item} : {count}")

# -----------------------------------------------------------
# 63. Separate even and odd numbers
# -----------------------------------------------------------
def exercise_63():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    evens = [x for x in my_list if x % 2 == 0]
    odds  = [x for x in my_list if x % 2 != 0]
    print(f"Original : {my_list}")
    print(f"Evens    : {evens}")
    print(f"Odds     : {odds}")

# -----------------------------------------------------------
# 64. Rotate list left / right
# -----------------------------------------------------------
def exercise_64():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    k = int(input("How many positions to rotate? "))
    n = len(my_list)
    k = k % n  # handle k > length
    left_rotated  = my_list[k:] + my_list[:k]
    right_rotated = my_list[-k:] + my_list[:-k]
    print(f"Original      : {my_list}")
    print(f"Left rotate   : {left_rotated}")
    print(f"Right rotate  : {right_rotated}")

# -----------------------------------------------------------
# 65. Find common elements in two lists
# -----------------------------------------------------------
def exercise_65():
    list1 = list(map(int, input("Enter first list  (space-separated): ").split()))
    list2 = list(map(int, input("Enter second list (space-separated): ").split()))
    common = list(set(list1) & set(list2))
    print(f"List 1  : {list1}")
    print(f"List 2  : {list2}")
    print(f"Common  : {sorted(common)}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 59
    lst = [1, 2, 2, 3, 4, 3, 5, 1]
    print(f"59. Original : {lst}")
    print(f"    No dupes : {list(dict.fromkeys(lst))}")

    # 60
    l1, l2 = [1, 2, 3], [4, 5, 6]
    print(f"\n60. {l1} + {l2} = {l1 + l2}")

    # 61
    lst = [10, 40, 20, 40, 30]
    u = sorted(set(lst), reverse=True)
    print(f"\n61. List: {lst}")
    print(f"    Second largest: {u[1]}")

    # 62
    lst = ["apple", "banana", "apple", "cherry", "banana", "apple"]
    freq = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1
    print(f"\n62. Frequency: {freq}")

    # 63
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"\n63. List  : {lst}")
    print(f"    Evens : {[x for x in lst if x % 2 == 0]}")
    print(f"    Odds  : {[x for x in lst if x % 2 != 0]}")

    # 64
    lst = [1, 2, 3, 4, 5]
    k = 2
    print(f"\n64. Original     : {lst}  (rotate by {k})")
    print(f"    Left rotate  : {lst[k:] + lst[:k]}")
    print(f"    Right rotate : {lst[-k:] + lst[:-k]}")

    # 65
    l1 = [1, 2, 3, 4, 5]
    l2 = [3, 4, 5, 6, 7]
    print(f"\n65. List 1 : {l1}")
    print(f"    List 2 : {l2}")
    print(f"    Common : {sorted(set(l1) & set(l2))}")
    
    
    # ============================================================
# Python Exercises 66–74  (Tuples, Sets, Dictionary)
# ============================================================

# -----------------------------------------------------------
# TUPLES
# -----------------------------------------------------------

# 66. Create tuple and access elements
def exercise_66():
    t = (10, 20, 30, 40, 50)
    print(f"Tuple          : {t}")
    print(f"First element  : {t[0]}")
    print(f"Last element   : {t[-1]}")
    print(f"Slice [1:4]    : {t[1:4]}")
    for i, val in enumerate(t):
        print(f"  Index {i} → {val}")

# 67. Convert list to tuple
def exercise_67():
    my_list = list(map(int, input("Enter numbers separated by spaces: ").split()))
    my_tuple = tuple(my_list)
    print(f"List  : {my_list}  type: {type(my_list)}")
    print(f"Tuple : {my_tuple}  type: {type(my_tuple)}")

# 68. Count elements in tuple
def exercise_68():
    t = (1, 2, 3, 2, 4, 2, 5)
    val = int(input("Enter value to count: "))
    print(f"Tuple         : {t}")
    print(f"Count of {val}   : {t.count(val)}")
    print(f"Total elements: {len(t)}")

# -----------------------------------------------------------
# SETS
# -----------------------------------------------------------

# 69. Perform union, intersection, difference
def exercise_69():
    a = set(map(int, input("Enter set A (space-separated): ").split()))
    b = set(map(int, input("Enter set B (space-separated): ").split()))
    print(f"Set A              : {a}")
    print(f"Set B              : {b}")
    print(f"Union      (A | B) : {a | b}")
    print(f"Intersection (A & B): {a & b}")
    print(f"Difference (A - B) : {a - b}")
    print(f"Difference (B - A) : {b - a}")
    print(f"Sym. Diff  (A ^ B) : {a ^ b}")

# 70. Remove duplicates using set
def exercise_70():
    my_list = list(map(int, input("Enter numbers (with duplicates): ").split()))
    unique = list(set(my_list))
    print(f"Original  : {my_list}")
    print(f"Unique    : {sorted(unique)}")

# 71. Check subset / superset
def exercise_71():
    a = set(map(int, input("Enter set A (space-separated): ").split()))
    b = set(map(int, input("Enter set B (space-separated): ").split()))
    print(f"Set A : {a}")
    print(f"Set B : {b}")
    print(f"A is subset of B   : {a.issubset(b)}")
    print(f"A is superset of B : {a.issuperset(b)}")
    print(f"A and B are disjoint: {a.isdisjoint(b)}")

# -----------------------------------------------------------
# DICTIONARY
# -----------------------------------------------------------

# 72. Create student record dictionary
def exercise_72():
    student = {
        "name"  : "Alice",
        "age"   : 20,
        "grade" : "A",
        "marks" : 95
    }
    print("Student Record:")
    print("-" * 25)
    for key, value in student.items():
        print(f"  {key:<8} : {value}")

# 73. Add / update key-value
def exercise_73():
    student = {"name": "Bob", "age": 19, "grade": "B"}
    print(f"Original  : {student}")
    student["email"] = "bob@email.com"    # add new key
    student["grade"] = "A"                # update existing key
    print(f"Updated   : {student}")

# 74. Delete key
def exercise_74():
    student = {"name": "Carol", "age": 21, "grade": "A", "city": "Delhi"}
    print(f"Original  : {student}")
    del student["city"]                   # delete specific key
    popped = student.pop("age")           # pop returns the removed value
    print(f"After del 'city' and pop 'age' ({popped}): {student}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 66
    t = (10, 20, 30, 40, 50)
    print(f"66. Tuple: {t}")
    print(f"    First={t[0]}, Last={t[-1]}, Slice[1:3]={t[1:3]}")

    # 67
    lst = [5, 10, 15, 20]
    tpl = tuple(lst)
    print(f"\n67. List {lst} → Tuple {tpl}  [{type(tpl).__name__}]")

    # 68
    t2 = (1, 2, 3, 2, 4, 2, 5)
    print(f"\n68. Tuple: {t2}")
    print(f"    count(2)={t2.count(2)}, len={len(t2)}")

    # 69
    A = {1, 2, 3, 4, 5}
    B = {3, 4, 5, 6, 7}
    print(f"\n69. A={A}, B={B}")
    print(f"    Union       : {A | B}")
    print(f"    Intersection: {A & B}")
    print(f"    Diff A-B    : {A - B}")
    print(f"    Sym Diff    : {A ^ B}")

    # 70
    lst = [1, 2, 2, 3, 4, 3, 5, 1]
    print(f"\n70. Original: {lst}")
    print(f"    Unique  : {sorted(set(lst))}")

    # 71
    X = {1, 2, 3}
    Y = {1, 2, 3, 4, 5}
    print(f"\n71. X={X}, Y={Y}")
    print(f"    X subset of Y  : {X.issubset(Y)}")
    print(f"    Y superset of X: {Y.issuperset(X)}")

    # 72
    student = {"name": "Alice", "age": 20, "grade": "A", "marks": 95}
    print(f"\n72. Student record: {student}")

    # 73
    student["email"] = "alice@email.com"
    student["grade"] = "A+"
    print(f"\n73. After add/update: {student}")

    # 74
    del student["age"]
    print(f"\n74. After deleting 'age': {student}")
    
    
    # ============================================================
# Python Exercises 75–90  (Dictionary continued + Functions)
# ============================================================
from functools import reduce
import math

# -----------------------------------------------------------
# DICTIONARY (continued)
# -----------------------------------------------------------

# 75. Sort dictionary by key / value
def exercise_75():
    d = {"banana": 3, "apple": 5, "cherry": 1, "date": 4}
    print(f"Original       : {d}")
    by_key   = dict(sorted(d.items()))
    by_value = dict(sorted(d.items(), key=lambda x: x[1]))
    by_value_desc = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
    print(f"Sort by key    : {by_key}")
    print(f"Sort by value ↑: {by_value}")
    print(f"Sort by value ↓: {by_value_desc}")

# 76. Count frequency of words
def exercise_76():
    sentence = input("Enter a sentence: ")
    words = sentence.lower().split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    print("Word frequencies:")
    for word, count in sorted(freq.items()):
        print(f"  {word:<15} : {count}")

# 77. Merge two dictionaries
def exercise_77():
    d1 = {"a": 1, "b": 2, "c": 3}
    d2 = {"c": 99, "d": 4, "e": 5}
    merged = {**d1, **d2}          # d2 values overwrite d1 on clash
    print(f"Dict 1  : {d1}")
    print(f"Dict 2  : {d2}")
    print(f"Merged  : {merged}")

# 78. Find key with maximum value
def exercise_78():
    scores = {"Alice": 88, "Bob": 95, "Carol": 72, "Dave": 95}
    max_key = max(scores, key=scores.get)
    print(f"Scores      : {scores}")
    print(f"Top scorer  : {max_key} ({scores[max_key]})")


# -----------------------------------------------------------
# LEVEL 6 — FUNCTIONS
# -----------------------------------------------------------

# 79. Function to add two numbers
def add(a, b):
    return a + b

def exercise_79():
    a = float(input("Enter first number : "))
    b = float(input("Enter second number: "))
    print(f"Sum = {add(a, b)}")

# 80. Function for factorial
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def exercise_80():
    n = int(input("Enter a number: "))
    print(f"{n}! = {factorial(n)}")

# 81. Function for prime check
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def exercise_81():
    n = int(input("Enter a number: "))
    print(f"{n} is {'a Prime' if is_prime(n) else 'NOT a Prime'} number")

# 82. Function returning multiple values
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers), sum(numbers) / len(numbers)

def exercise_82():
    nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
    mn, mx, total, avg = get_stats(nums)
    print(f"Min={mn}, Max={mx}, Sum={total}, Avg={avg:.2f}")

# 83. Recursive factorial
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

def exercise_83():
    n = int(input("Enter a number: "))
    print(f"{n}! (recursive) = {factorial_recursive(n)}")

# 84. Recursive Fibonacci
def fib_recursive(n):
    if n <= 0: return 0
    if n == 1: return 1
    return fib_recursive(n - 1) + fib_recursive(n - 2)

def exercise_84():
    n = int(input("How many Fibonacci terms? "))
    series = [fib_recursive(i) for i in range(n)]
    print(f"Fibonacci ({n} terms): {series}")

# 85. Lambda function examples
def exercise_85():
    square   = lambda x: x ** 2
    cube     = lambda x: x ** 3
    add_two  = lambda a, b: a + b
    is_even  = lambda x: x % 2 == 0
    greet    = lambda name: f"Hello, {name}!"

    print(f"square(5)        = {square(5)}")
    print(f"cube(3)          = {cube(3)}")
    print(f"add_two(4, 6)    = {add_two(4, 6)}")
    print(f"is_even(7)       = {is_even(7)}")
    print(f"greet('Python')  = {greet('Python')}")

# 86. Map / filter / reduce
def exercise_86():
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    squared  = list(map(lambda x: x ** 2, nums))
    evens    = list(filter(lambda x: x % 2 == 0, nums))
    total    = reduce(lambda a, b: a + b, nums)
    print(f"Original : {nums}")
    print(f"map (x²) : {squared}")
    print(f"filter   : {evens}")
    print(f"reduce (+): {total}")

# 87. Default arguments demo
def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"

def exercise_87():
    print(greet("Alice"))                            # all defaults
    print(greet("Bob", "Hi"))                        # custom greeting
    print(greet("Carol", "Good morning", "."))       # all custom

# 88. *args and **kwargs example
def args_demo(*args):
    print(f"*args   : {args}")
    print(f"Sum     : {sum(args)}")

def kwargs_demo(**kwargs):
    print("**kwargs:")
    for key, value in kwargs.items():
        print(f"  {key} = {value}")

def combined(name, *args, **kwargs):
    print(f"Name    : {name}")
    print(f"Scores  : {args}")
    print(f"Details : {kwargs}")

def exercise_88():
    args_demo(1, 2, 3, 4, 5)
    print()
    kwargs_demo(name="Alice", age=20, city="Delhi")
    print()
    combined("Bob", 85, 90, 78, grade="A", year=2)

# 89. Menu-driven calculator using functions
def calc_add(a, b):      return a + b
def calc_sub(a, b):      return a - b
def calc_mul(a, b):      return a * b
def calc_div(a, b):      return a / b if b != 0 else "Error: Division by zero"
def calc_mod(a, b):      return a % b
def calc_power(a, b):    return a ** b

def exercise_89():
    ops = {
        "1": ("+",  calc_add),
        "2": ("-",  calc_sub),
        "3": ("*",  calc_mul),
        "4": ("/",  calc_div),
        "5": ("%",  calc_mod),
        "6": ("**", calc_power),
    }
    print("==== Calculator ====")
    for k, (sym, _) in ops.items():
        print(f"  {k}. {sym}")
    choice = input("Choose operation (1-6): ")
    if choice in ops:
        a = float(input("Enter first number : "))
        b = float(input("Enter second number: "))
        sym, func = ops[choice]
        print(f"Result: {a} {sym} {b} = {func(a, b)}")
    else:
        print("Invalid choice.")

# 90. Bank account simulation using functions
def create_account(name, balance=0):
    return {"name": name, "balance": balance, "transactions": []}

def deposit(account, amount):
    if amount > 0:
        account["balance"] += amount
        account["transactions"].append(f"+ ₹{amount}")
    return account

def withdraw(account, amount):
    if amount > account["balance"]:
        print("Insufficient funds!")
    elif amount > 0:
        account["balance"] -= amount
        account["transactions"].append(f"- ₹{amount}")
    return account

def show_balance(account):
    print(f"Account  : {account['name']}")
    print(f"Balance  : ₹{account['balance']}")
    print(f"History  : {account['transactions']}")

def exercise_90():
    acc = create_account("Alice", 1000)
    deposit(acc, 500)
    withdraw(acc, 200)
    withdraw(acc, 2000)
    deposit(acc, 300)
    show_balance(acc)


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    print("75. Sort dictionary by key/value:")
    exercise_75()

    print("\n76. Word frequency in 'to be or not to be':")
    sentence = "to be or not to be"
    freq = {}
    for w in sentence.split():
        freq[w] = freq.get(w, 0) + 1
    print(f"    {freq}")

    print("\n77. Merge two dicts:")
    exercise_77()

    print("\n78. Key with max value:")
    exercise_78()

    print("\n79. add(3, 7) =", add(3, 7))

    print("\n80. factorial(6) =", factorial(6))

    print("\n81. is_prime checks:", {n: is_prime(n) for n in [2, 7, 10, 13, 15]})

    print("\n82. get_stats([4,7,2,9,1]):", get_stats([4, 7, 2, 9, 1]))

    print("\n83. factorial_recursive(5) =", factorial_recursive(5))

    print("\n84. Fibonacci (7 terms):", [fib_recursive(i) for i in range(7)])

    print("\n85. Lambda examples:")
    exercise_85()

    print("\n86. Map/Filter/Reduce:")
    exercise_86()

    print("\n87. Default arguments:")
    exercise_87()

    print("\n88. *args and **kwargs:")
    exercise_88()

    print("\n90. Bank account simulation:")
    exercise_90()
    
    
    # ============================================================
# Python Exercises 91–92  (File Handling)
# ============================================================

# -----------------------------------------------------------
# 91. Write text to file
# -----------------------------------------------------------
def exercise_91():
    filename = input("Enter filename (e.g. notes.txt): ")
    print("Enter text to write (type 'DONE' on a new line to finish):")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "DONE":
            break
        lines.append(line)
    with open(filename, "w") as f:
        f.write("\n".join(lines))
    print(f"✅ Written to '{filename}' successfully.")

# -----------------------------------------------------------
# 92. Read file content
# -----------------------------------------------------------
def exercise_92():
    filename = input("Enter filename to read: ")
    try:
        with open(filename, "r") as f:
            content = f.read()
        print(f"\n--- Contents of '{filename}' ---")
        print(content)
        print(f"--- End of file ({len(content.splitlines())} lines) ---")
    except FileNotFoundError:
        print(f"❌ Error: '{filename}' not found.")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 91 — Write to file
    filename = "sample.txt"
    content  = "Hello, Python!\nFile handling is easy.\nLine 3 here."

    with open(filename, "w") as f:
        f.write(content)
    print(f"91. Written to '{filename}':")
    print(f"    {repr(content)}")

    # 92 — Read from file
    with open(filename, "r") as f:
        data = f.read()
    print(f"\n92. Read from '{filename}':")
    print("-" * 30)
    print(data)
    print("-" * 30)
    print(f"    Total lines : {len(data.splitlines())}")
    print(f"    Total chars : {len(data)}")

    # Bonus — append mode
    with open(filename, "a") as f:
        f.write("\nAppended line.")
    print("\n    After append:")
    with open(filename, "r") as f:
        for i, line in enumerate(f, 1):
            print(f"    Line {i}: {line.rstrip()}")
            
            
            # ============================================================
# Python Exercises 93–110
# (File Handling, Exception Handling, OOP)
# ============================================================
import csv
import os

# -----------------------------------------------------------
# 93. Append to file
# -----------------------------------------------------------
def exercise_93():
    filename = "notes.txt"
    text = input("Enter text to append: ")
    with open(filename, "a") as f:
        f.write("\n" + text)
    print(f"✅ Appended to '{filename}'.")

# -----------------------------------------------------------
# 94. Count lines / words / characters in file
# -----------------------------------------------------------
def exercise_94():
    filename = input("Enter filename: ")
    try:
        with open(filename, "r") as f:
            content = f.read()
        lines = content.splitlines()
        words = content.split()
        chars = len(content)
        print(f"Lines : {len(lines)}")
        print(f"Words : {len(words)}")
        print(f"Chars : {chars}")
    except FileNotFoundError:
        print(f"❌ '{filename}' not found.")

# -----------------------------------------------------------
# 95. Copy file
# -----------------------------------------------------------
def exercise_95():
    src  = input("Source filename      : ")
    dest = input("Destination filename : ")
    try:
        with open(src, "r") as f:
            content = f.read()
        with open(dest, "w") as f:
            f.write(content)
        print(f"✅ '{src}' copied to '{dest}'.")
    except FileNotFoundError:
        print(f"❌ '{src}' not found.")

# -----------------------------------------------------------
# 96. Read CSV file
# -----------------------------------------------------------
def exercise_96():
    filename = input("Enter CSV filename: ")
    try:
        with open(filename, "r", newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        print(f"{'':=<40}")
        print(f"Columns: {reader.fieldnames}")
        for row in rows:
            print(dict(row))
        print(f"Total rows: {len(rows)}")
    except FileNotFoundError:
        print(f"❌ '{filename}' not found.")

# -----------------------------------------------------------
# 97. Write CSV file
# -----------------------------------------------------------
def exercise_97():
    filename = "students.csv"
    students = [
        {"Name": "Alice",  "Age": 20, "Grade": "A"},
        {"Name": "Bob",    "Age": 22, "Grade": "B"},
        {"Name": "Carol",  "Age": 21, "Grade": "A+"},
    ]
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Age", "Grade"])
        writer.writeheader()
        writer.writerows(students)
    print(f"✅ Written {len(students)} records to '{filename}'.")

# -----------------------------------------------------------
# 98. Search word in file
# -----------------------------------------------------------
def exercise_98():
    filename = input("Enter filename: ")
    word     = input("Enter word to search: ")
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
        found = [(i+1, line.rstrip()) for i, line in enumerate(lines)
                 if word.lower() in line.lower()]
        if found:
            print(f"'{word}' found on {len(found)} line(s):")
            for line_no, line in found:
                print(f"  Line {line_no}: {line}")
        else:
            print(f"'{word}' not found in '{filename}'.")
    except FileNotFoundError:
        print(f"❌ '{filename}' not found.")

# -----------------------------------------------------------
# 99. Replace word in file
# -----------------------------------------------------------
def exercise_99():
    filename = input("Enter filename: ")
    old_word = input("Word to replace: ")
    new_word = input("Replace with   : ")
    try:
        with open(filename, "r") as f:
            content = f.read()
        count   = content.lower().count(old_word.lower())
        updated = content.replace(old_word, new_word)
        with open(filename, "w") as f:
            f.write(updated)
        print(f"✅ Replaced {count} occurrence(s) of '{old_word}' → '{new_word}'.")
    except FileNotFoundError:
        print(f"❌ '{filename}' not found.")

# -----------------------------------------------------------
# 100. Student marks file system
# -----------------------------------------------------------
MARKS_FILE = "marks.txt"

def save_student(name, marks):
    with open(MARKS_FILE, "a") as f:
        f.write(f"{name},{','.join(map(str, marks))}\n")

def read_all_students():
    students = []
    try:
        with open(MARKS_FILE, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                name  = parts[0]
                marks = list(map(float, parts[1:]))
                students.append((name, marks))
    except FileNotFoundError:
        pass
    return students

def exercise_100():
    while True:
        print("\n1. Add student  2. View all  3. Exit")
        ch = input("Choice: ")
        if ch == "1":
            name  = input("Student name: ")
            marks = list(map(float, input("Enter marks (space-separated): ").split()))
            save_student(name, marks)
            print(f"Saved {name}.")
        elif ch == "2":
            students = read_all_students()
            if not students:
                print("No records found.")
            else:
                print(f"\n{'Name':<15} {'Marks':<25} {'Avg':>6}")
                print("-" * 45)
                for name, marks in students:
                    avg = sum(marks) / len(marks)
                    print(f"{name:<15} {str(marks):<25} {avg:>6.1f}")
        elif ch == "3":
            break


# ============================================================
# LEVEL 8 — EXCEPTION HANDLING
# ============================================================

# 101. Handle division by zero
def exercise_101():
    try:
        a = float(input("Enter numerator  : "))
        b = float(input("Enter denominator: "))
        print(f"Result = {a / b}")
    except ZeroDivisionError:
        print("❌ Error: Cannot divide by zero!")

# 102. Handle invalid input
def exercise_102():
    try:
        n = int(input("Enter an integer: "))
        print(f"You entered: {n}")
    except ValueError:
        print("❌ Error: Invalid input — please enter a whole number.")

# 103. Multiple exceptions
def exercise_103():
    try:
        lst = [10, 20, 30]
        idx = int(input(f"Enter index (list has {len(lst)} items): "))
        val = int(input("Enter divisor: "))
        print(f"Result = {lst[idx] / val}")
    except IndexError:
        print("❌ IndexError: Index out of range.")
    except ZeroDivisionError:
        print("❌ ZeroDivisionError: Cannot divide by zero.")
    except ValueError:
        print("❌ ValueError: Please enter valid integers.")

# 104. Use finally block
def exercise_104():
    filename = "test_file.txt"
    f = None
    try:
        f = open(filename, "r")
        print(f.read())
    except FileNotFoundError:
        print(f"❌ '{filename}' not found.")
    finally:
        if f:
            f.close()
        print("🔒 File closed (finally block executed).")

# 105. Custom exception
class NegativeNumberError(Exception):
    def __init__(self, value):
        super().__init__(f"Negative numbers not allowed: {value}")

def square_root(n):
    if n < 0:
        raise NegativeNumberError(n)
    return n ** 0.5

def exercise_105():
    try:
        n = float(input("Enter a number for square root: "))
        print(f"√{n} = {square_root(n):.4f}")
    except NegativeNumberError as e:
        print(f"❌ Custom Error: {e}")

# 106. Try-except-else example
def exercise_106():
    try:
        a = float(input("Enter number   : "))
        b = float(input("Enter divisor  : "))
        result = a / b
    except ZeroDivisionError:
        print("❌ Cannot divide by zero.")
    except ValueError:
        print("❌ Invalid input.")
    else:
        print(f"✅ Success! {a} / {b} = {result:.4f}")
    finally:
        print("   (finally always runs)")

# 107. File not found exception
def exercise_107():
    filename = input("Enter filename to open: ")
    try:
        with open(filename, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print(f"❌ FileNotFoundError: '{filename}' does not exist.")
    except PermissionError:
        print(f"❌ PermissionError: No permission to read '{filename}'.")


# ============================================================
# LEVEL 9 — OOP (Object Oriented Programming)
# ============================================================

# 108. Create class Student
class Student:
    school = "Python High School"     # class variable

    def __init__(self, name, age, grade):
        self.name  = name             # instance variables
        self.age   = age
        self.grade = grade

    def display(self):
        print(f"Name  : {self.name}")
        print(f"Age   : {self.age}")
        print(f"Grade : {self.grade}")
        print(f"School: {Student.school}")

def exercise_108():
    s = Student("Alice", 20, "A")
    s.display()

# 109. Constructor example
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width  = width
        print(f"Rectangle created: {length} x {width}")

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

def exercise_109():
    l = float(input("Enter length: "))
    w = float(input("Enter width : "))
    rect = Rectangle(l, w)
    print(f"Area      = {rect.area()}")
    print(f"Perimeter = {rect.perimeter()}")

# 110. Method inside class
class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):       return self.a + self.b
    def subtract(self):  return self.a - self.b
    def multiply(self):  return self.a * self.b
    def divide(self):
        if self.b == 0:
            return "Error: Division by zero"
        return self.a / self.b

    def show_all(self):
        print(f"a={self.a}, b={self.b}")
        print(f"  Add      : {self.add()}")
        print(f"  Subtract : {self.subtract()}")
        print(f"  Multiply : {self.multiply()}")
        print(f"  Divide   : {self.divide()}")

def exercise_110():
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    Calculator(a, b).show_all()


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 93 — Append
    with open("demo.txt", "w") as f: f.write("Line 1")
    with open("demo.txt", "a") as f: f.write("\nLine 2 (appended)")
    with open("demo.txt", "r") as f: print(f"93. Appended file:\n{f.read()}")

    # 94 — Count
    text = "Hello World\nPython is great\nFile handling"
    with open("demo.txt", "w") as f: f.write(text)
    lines = text.splitlines(); words = text.split()
    print(f"\n94. Lines={len(lines)}, Words={len(words)}, Chars={len(text)}")

    # 95 — Copy
    with open("demo_copy.txt", "w") as f: f.write(text)
    print("\n95. File copied to 'demo_copy.txt' ✅")

    # 97 — Write CSV
    exercise_97()

    # 96 — Read CSV
    with open("students.csv", "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    print(f"\n96. CSV rows read: {rows}")

    # 98 — Search
    print("\n98. Search 'Python' in demo.txt:")
    with open("demo.txt", "r") as f:
        for i, line in enumerate(f, 1):
            if "Python" in line:
                print(f"  Line {i}: {line.rstrip()}")

    # 99 — Replace
    with open("demo.txt", "r") as f: content = f.read()
    updated = content.replace("Python", "Java")
    with open("demo.txt", "w") as f: f.write(updated)
    print("\n99. Replaced 'Python' with 'Java' in demo.txt ✅")

    # 101
    print("\n101. Division by zero:")
    try:    print(10 / 0)
    except ZeroDivisionError as e: print(f"  ❌ {e}")

    # 102
    print("\n102. Invalid input:")
    try:    n = int("abc")
    except ValueError as e: print(f"  ❌ {e}")

    # 103
    print("\n103. Multiple exceptions:")
    try:    print([1,2,3][10])
    except IndexError as e: print(f"  ❌ IndexError: {e}")

    # 104
    print("\n104. Finally block:")
    try:    open("nonexistent.xyz")
    except FileNotFoundError: print("  ❌ File not found")
    finally: print("  🔒 Finally executed")

    # 105
    print("\n105. Custom exception:")
    try:    print(square_root(-9))
    except NegativeNumberError as e: print(f"  ❌ {e}")

    # 106
    print("\n106. Try-except-else:")
    try:    r = 10 / 2
    except: print("  Error")
    else:   print(f"  ✅ 10 / 2 = {r}")
    finally: print("  (finally ran)")

    # 107
    print("\n107. FileNotFoundError:")
    try:    open("ghost.txt")
    except FileNotFoundError as e: print(f"  ❌ {e}")

    # 108
    print("\n108. Student class:")
    s = Student("Alice", 20, "A")
    s.display()

    # 109
    print("\n109. Rectangle constructor:")
    r = Rectangle(5, 3)
    print(f"  Area={r.area()}, Perimeter={r.perimeter()}")

    # 110
    print("\n110. Calculator class methods:")
    Calculator(12, 4).show_all()

    # cleanup
    for f in ["demo.txt", "demo_copy.txt", "students.csv"]:
        if os.path.exists(f): os.remove(f)
        
        
        # ============================================================
# Python Exercises 111–130
# OOP Advanced + Level 10 Practical Programs
# ============================================================
import random
import string

# ============================================================
# LEVEL 9 OOP (continued)
# ============================================================

# -----------------------------------------------------------
# 111. Encapsulation example
# -----------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner    = owner
        self.__balance = balance          # private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"  Deposited ₹{amount}. Balance: ₹{self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("  ❌ Insufficient funds.")
        elif amount > 0:
            self.__balance -= amount
            print(f"  Withdrew ₹{amount}. Balance: ₹{self.__balance}")

    def get_balance(self):                # public getter
        return self.__balance

# -----------------------------------------------------------
# 112. Inheritance demo
# -----------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

    def info(self):
        return f"Animal: {self.name}"

class Dog(Animal):
    def speak(self):                      # overrides parent
        return f"{self.name} says: Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"

# -----------------------------------------------------------
# 113. Multiple inheritance
# -----------------------------------------------------------
class Flyable:
    def fly(self):
        return f"{self.name} can fly 🐦"

class Swimmable:
    def swim(self):
        return f"{self.name} can swim 🐟"

class Duck(Animal, Flyable, Swimmable):
    def speak(self):
        return f"{self.name} says: Quack!"

# -----------------------------------------------------------
# 114. Method overriding
# -----------------------------------------------------------
class Shape:
    def area(self):
        return 0

    def describe(self):
        return f"Shape with area = {self.area()}"

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14159 * self.r ** 2, 2)

class Triangle(Shape):
    def __init__(self, b, h):
        self.b, self.h = b, h
    def area(self):
        return 0.5 * self.b * self.h

# -----------------------------------------------------------
# 115. Operator overloading
# -----------------------------------------------------------
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

# -----------------------------------------------------------
# 116. Class method vs static method
# -----------------------------------------------------------
class MathUtils:
    pi = 3.14159

    @classmethod
    def circle_area(cls, r):              # access class variables
        return cls.pi * r ** 2

    @staticmethod
    def add(a, b):                        # no access to class/instance
        return a + b

    @staticmethod
    def is_even(n):
        return n % 2 == 0

# -----------------------------------------------------------
# 117. Bank account class project
# -----------------------------------------------------------
class AdvancedBankAccount:
    _total_accounts = 0

    def __init__(self, owner, pin, balance=0):
        self.__owner   = owner
        self.__pin     = pin
        self.__balance = balance
        self.__history = []
        AdvancedBankAccount._total_accounts += 1

    def __verify(self, pin):
        return pin == self.__pin

    def deposit(self, amount, pin):
        if not self.__verify(pin):
            return "❌ Wrong PIN."
        if amount <= 0:
            return "❌ Invalid amount."
        self.__balance += amount
        self.__history.append(f"Deposit  +₹{amount}")
        return f"✅ Deposited ₹{amount}. Balance: ₹{self.__balance}"

    def withdraw(self, amount, pin):
        if not self.__verify(pin):
            return "❌ Wrong PIN."
        if amount > self.__balance:
            return "❌ Insufficient funds."
        self.__balance -= amount
        self.__history.append(f"Withdraw -₹{amount}")
        return f"✅ Withdrew ₹{amount}. Balance: ₹{self.__balance}"

    def statement(self, pin):
        if not self.__verify(pin):
            return "❌ Wrong PIN."
        lines = [f"Account: {self.__owner}", f"Balance: ₹{self.__balance}",
                 "--- Transactions ---"] + self.__history
        return "\n".join(lines)

    @classmethod
    def total_accounts(cls):
        return cls._total_accounts

# -----------------------------------------------------------
# 118. Library management mini system
# -----------------------------------------------------------
class Book:
    def __init__(self, title, author, copies=1):
        self.title   = title
        self.author  = author
        self.copies  = copies
        self.issued  = 0

    def __str__(self):
        return f"'{self.title}' by {self.author} | Available: {self.copies - self.issued}"

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.title] = book
        print(f"  📚 Added: {book}")

    def issue_book(self, title, member):
        if title in self.books:
            b = self.books[title]
            if b.issued < b.copies:
                b.issued += 1
                print(f"  ✅ '{title}' issued to {member}.")
            else:
                print(f"  ❌ '{title}' not available.")
        else:
            print(f"  ❌ '{title}' not found.")

    def return_book(self, title):
        if title in self.books:
            b = self.books[title]
            if b.issued > 0:
                b.issued -= 1
                print(f"  ✅ '{title}' returned.")

    def show_all(self):
        print("  Library Catalogue:")
        for book in self.books.values():
            print(f"    {book}")

# -----------------------------------------------------------
# 119. Employee payroll system
# -----------------------------------------------------------
class Employee:
    def __init__(self, name, emp_id, basic_salary):
        self.name         = name
        self.emp_id       = emp_id
        self.basic_salary = basic_salary

    def calculate_pay(self):
        hra  = self.basic_salary * 0.20
        da   = self.basic_salary * 0.50
        gross = self.basic_salary + hra + da
        tax  = gross * 0.10
        net  = gross - tax
        return {"basic": self.basic_salary, "hra": hra, "da": da,
                "gross": gross, "tax": tax, "net": net}

    def pay_slip(self):
        pay = self.calculate_pay()
        print(f"  {'='*30}")
        print(f"  Name    : {self.name}  (ID: {self.emp_id})")
        print(f"  {'='*30}")
        for k, v in pay.items():
            print(f"  {k.upper():<8}: ₹{v:>10.2f}")
        print(f"  {'='*30}")

class Manager(Employee):
    def __init__(self, name, emp_id, basic_salary, bonus):
        super().__init__(name, emp_id, basic_salary)
        self.bonus = bonus

    def calculate_pay(self):
        pay = super().calculate_pay()
        pay["bonus"] = self.bonus
        pay["net"]  += self.bonus
        return pay

# -----------------------------------------------------------
# 120. Student result management
# -----------------------------------------------------------
class StudentResult:
    GRADES = [(90,"A+"), (80,"A"), (70,"B"), (60,"C"), (50,"D"), (0,"F")]

    def __init__(self, name, roll):
        self.name    = name
        self.roll    = roll
        self.subjects = {}

    def add_marks(self, subject, marks):
        self.subjects[subject] = marks

    def get_grade(self, avg):
        for threshold, grade in self.GRADES:
            if avg >= threshold:
                return grade

    def result(self):
        total = sum(self.subjects.values())
        avg   = total / len(self.subjects) if self.subjects else 0
        grade = self.get_grade(avg)
        status = "PASS" if avg >= 50 else "FAIL"
        print(f"  {'='*35}")
        print(f"  Name: {self.name}  Roll: {self.roll}")
        print(f"  {'-'*35}")
        for sub, marks in self.subjects.items():
            print(f"  {sub:<15}: {marks}")
        print(f"  {'-'*35}")
        print(f"  Total : {total}  Avg: {avg:.1f}  Grade: {grade}  [{status}]")
        print(f"  {'='*35}")


# ============================================================
# LEVEL 10 — Practical Lab Programs
# ============================================================

# -----------------------------------------------------------
# 121. ATM simulation
# -----------------------------------------------------------
class ATM:
    def __init__(self, pin, balance=10000):
        self.__pin     = pin
        self.__balance = balance
        self.__locked  = False
        self.__attempts = 0

    def __verify(self, pin):
        if self.__locked:
            return False, "🔒 Card blocked after 3 wrong attempts."
        if pin == self.__pin:
            self.__attempts = 0
            return True, ""
        self.__attempts += 1
        if self.__attempts >= 3:
            self.__locked = True
            return False, "🔒 3 wrong attempts — card blocked!"
        return False, f"❌ Wrong PIN. {3 - self.__attempts} attempt(s) left."

    def check_balance(self, pin):
        ok, msg = self.__verify(pin)
        return f"Balance: ₹{self.__balance}" if ok else msg

    def withdraw(self, pin, amount):
        ok, msg = self.__verify(pin)
        if not ok: return msg
        if amount > self.__balance: return "❌ Insufficient balance."
        if amount <= 0: return "❌ Invalid amount."
        self.__balance -= amount
        return f"✅ ₹{amount} dispensed. Remaining: ₹{self.__balance}"

    def change_pin(self, old_pin, new_pin):
        ok, msg = self.__verify(old_pin)
        if not ok: return msg
        self.__pin = new_pin
        return "✅ PIN changed successfully."

# -----------------------------------------------------------
# 122. Quiz game
# -----------------------------------------------------------
class QuizGame:
    QUESTIONS = [
        ("What is the output of print(2**3)?", ["6","8","9","16"], "8"),
        ("Which keyword defines a function?", ["class","def","func","define"], "def"),
        ("What does len([1,2,3]) return?",    ["1","2","3","4"], "3"),
        ("Which is immutable?",               ["list","dict","tuple","set"], "tuple"),
        ("Output of 10 % 3?",                 ["1","2","3","0"], "1"),
    ]

    def play(self):
        score = 0
        questions = random.sample(self.QUESTIONS, len(self.QUESTIONS))
        print("\n🧠 Python Quiz — 5 Questions\n")
        for i, (q, opts, ans) in enumerate(questions, 1):
            print(f"Q{i}. {q}")
            for j, opt in enumerate(opts, 1):
                print(f"   {j}. {opt}")
            choice = input("Your answer (1-4): ").strip()
            try:
                if opts[int(choice)-1] == ans:
                    print("  ✅ Correct!\n"); score += 1
                else:
                    print(f"  ❌ Wrong! Answer: {ans}\n")
            except (ValueError, IndexError):
                print(f"  ❌ Invalid. Answer: {ans}\n")
        print(f"🏆 Score: {score}/{len(questions)}")

# -----------------------------------------------------------
# 123. Number guessing game
# -----------------------------------------------------------
def number_guessing_game():
    secret   = random.randint(1, 100)
    attempts = 0
    max_att  = 7
    print(f"🎯 Guess the number (1–100). You have {max_att} attempts.")
    while attempts < max_att:
        try:
            guess = int(input(f"Attempt {attempts+1}/{max_att}: "))
            attempts += 1
            if guess == secret:
                print(f"🎉 Correct in {attempts} attempt(s)!"); return
            elif guess < secret:
                print("  ↑ Too low!")
            else:
                print("  ↓ Too high!")
        except ValueError:
            print("  Please enter a valid number.")
    print(f"💀 Game over! The number was {secret}.")

# -----------------------------------------------------------
# 124. Password generator
# -----------------------------------------------------------
def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    chars = string.ascii_lowercase
    guaranteed = []
    if use_upper:
        chars += string.ascii_uppercase
        guaranteed.append(random.choice(string.ascii_uppercase))
    if use_digits:
        chars += string.digits
        guaranteed.append(random.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*"
        chars += symbols
        guaranteed.append(random.choice(symbols))
    rest = [random.choice(chars) for _ in range(length - len(guaranteed))]
    password = guaranteed + rest
    random.shuffle(password)
    return "".join(password)

# -----------------------------------------------------------
# 125. Contact book
# -----------------------------------------------------------
class ContactBook:
    def __init__(self):
        self.contacts = {}

    def add(self, name, phone, email=""):
        self.contacts[name.lower()] = {"name": name, "phone": phone, "email": email}
        print(f"  ✅ {name} added.")

    def search(self, name):
        c = self.contacts.get(name.lower())
        if c:
            print(f"  📞 {c['name']} | {c['phone']} | {c['email']}")
        else:
            print(f"  ❌ '{name}' not found.")

    def delete(self, name):
        if self.contacts.pop(name.lower(), None):
            print(f"  🗑 '{name}' deleted.")
        else:
            print(f"  ❌ '{name}' not found.")

    def show_all(self):
        if not self.contacts:
            print("  (empty)")
        for c in sorted(self.contacts.values(), key=lambda x: x["name"]):
            print(f"  {c['name']:<15} | {c['phone']:<15} | {c['email']}")

# -----------------------------------------------------------
# 126. To-do list app
# -----------------------------------------------------------
class ToDoList:
    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append({"task": task, "done": False})
        print(f"  ➕ Added: '{task}'")

    def complete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True
            print(f"  ✅ Completed: '{self.tasks[index]['task']}'")

    def delete(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"  🗑 Deleted: '{removed['task']}'")

    def show(self):
        if not self.tasks:
            print("  📭 No tasks.")
            return
        for i, t in enumerate(self.tasks):
            status = "✅" if t["done"] else "⬜"
            print(f"  {i}. {status} {t['task']}")

# -----------------------------------------------------------
# 127. Tic-Tac-Toe game
# -----------------------------------------------------------
class TicTacToe:
    def __init__(self):
        self.board  = [" "] * 9
        self.current = "X"

    def display(self):
        b = self.board
        print(f"\n  {b[0]} | {b[1]} | {b[2]}")
        print("  ---------")
        print(f"  {b[3]} | {b[4]} | {b[5]}")
        print("  ---------")
        print(f"  {b[6]} | {b[7]} | {b[8]}\n")

    def check_winner(self):
        wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in wins:
            if self.board[a] == self.board[b] == self.board[c] != " ":
                return self.board[a]
        return "Draw" if " " not in self.board else None

    def play(self):
        print("🎮 Tic-Tac-Toe (positions 1-9)")
        while True:
            self.display()
            try:
                pos = int(input(f"  Player {self.current}, choose (1-9): ")) - 1
                if not (0 <= pos <= 8) or self.board[pos] != " ":
                    print("  Invalid move. Try again."); continue
                self.board[pos] = self.current
                winner = self.check_winner()
                if winner:
                    self.display()
                    print(f"  🏆 {'Draw!' if winner=='Draw' else f'Player {winner} wins!'}"); return
                self.current = "O" if self.current == "X" else "X"
            except ValueError:
                print("  Enter a number 1-9.")

# -----------------------------------------------------------
# 128. Student grade calculator
# -----------------------------------------------------------
def student_grade_calculator():
    name = input("Student name: ")
    subjects = {}
    n = int(input("Number of subjects: "))
    for _ in range(n):
        sub   = input("  Subject name : ")
        marks = float(input(f"  Marks in {sub}: "))
        subjects[sub] = marks
    total = sum(subjects.values())
    avg   = total / n
    grade = "A+" if avg>=90 else "A" if avg>=80 else "B" if avg>=70 else \
            "C" if avg>=60 else "D" if avg>=50 else "F"
    status = "PASS" if avg >= 50 else "FAIL"
    print(f"\n  {'='*30}")
    print(f"  {name}")
    for s, m in subjects.items():
        print(f"  {s:<15}: {m:.1f}")
    print(f"  Total: {total:.1f}  Avg: {avg:.1f}  Grade: {grade}  [{status}]")

# -----------------------------------------------------------
# 129. Expense tracker
# -----------------------------------------------------------
class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add(self, description, amount, category="General"):
        self.expenses.append({"desc": description, "amount": amount, "cat": category})
        print(f"  ➕ {description}: ₹{amount} [{category}]")

    def total(self):
        return sum(e["amount"] for e in self.expenses)

    def by_category(self):
        cats = {}
        for e in self.expenses:
            cats[e["cat"]] = cats.get(e["cat"], 0) + e["amount"]
        return cats

    def summary(self):
        print(f"\n  {'='*35}")
        print(f"  {'Description':<20} {'Amount':>8} {'Category'}")
        print(f"  {'-'*35}")
        for e in self.expenses:
            print(f"  {e['desc']:<20} ₹{e['amount']:>7.2f} {e['cat']}")
        print(f"  {'-'*35}")
        print(f"  Total Expenses: ₹{self.total():.2f}")
        print(f"\n  By Category:")
        for cat, amt in self.by_category().items():
            print(f"    {cat:<15}: ₹{amt:.2f}")

# -----------------------------------------------------------
# 130. Inventory management
# -----------------------------------------------------------
class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, name, qty, price):
        if name in self.items:
            self.items[name]["qty"] += qty
        else:
            self.items[name] = {"qty": qty, "price": price}
        print(f"  ✅ {name}: qty={self.items[name]['qty']}, price=₹{price}")

    def sell_item(self, name, qty):
        if name not in self.items:
            print(f"  ❌ '{name}' not found.")
        elif self.items[name]["qty"] < qty:
            print(f"  ❌ Only {self.items[name]['qty']} units available.")
        else:
            self.items[name]["qty"] -= qty
            revenue = qty * self.items[name]["price"]
            print(f"  💰 Sold {qty}x {name} = ₹{revenue}")

    def low_stock(self, threshold=5):
        low = {k: v for k, v in self.items.items() if v["qty"] <= threshold}
        if low:
            print("  ⚠️ Low stock items:")
            for name, data in low.items():
                print(f"    {name}: {data['qty']} units left")

    def show(self):
        print(f"\n  {'Item':<15} {'Qty':>6} {'Price':>10} {'Value':>10}")
        print(f"  {'-'*45}")
        total_value = 0
        for name, data in self.items.items():
            value = data["qty"] * data["price"]
            total_value += value
            print(f"  {name:<15} {data['qty']:>6} ₹{data['price']:>9.2f} ₹{value:>9.2f}")
        print(f"  {'-'*45}")
        print(f"  {'Total Value':<15} {'':>6} {'':>10} ₹{total_value:>9.2f}")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 111 — Encapsulation
    print("111. Encapsulation:")
    acc = BankAccount("Alice", 500)
    acc.deposit(200)
    acc.withdraw(100)
    acc.withdraw(1000)
    print(f"  Balance (via getter): ₹{acc.get_balance()}")

    # 112 — Inheritance
    print("\n112. Inheritance:")
    for animal in [Dog("Rex"), Cat("Whiskers")]:
        print(f"  {animal.speak()}  |  {animal.info()}")

    # 113 — Multiple inheritance
    print("\n113. Multiple Inheritance:")
    d = Duck("Donald")
    print(f"  {d.speak()}")
    print(f"  {d.fly()}")
    print(f"  {d.swim()}")

    # 114 — Method overriding
    print("\n114. Method Overriding:")
    for shape in [Circle(5), Triangle(6, 4)]:
        print(f"  {shape.__class__.__name__}: {shape.describe()}")

    # 115 — Operator overloading
    print("\n115. Operator Overloading:")
    v1, v2 = Vector(3, 4), Vector(1, 2)
    print(f"  v1={v1}, v2={v2}")
    print(f"  v1+v2={v1+v2}, v1-v2={v1-v2}, v1*3={v1*3}")
    print(f"  v1==v2: {v1==v2}")

    # 116 — Class vs static method
    print("\n116. Class vs Static Method:")
    print(f"  Circle area (r=5): {MathUtils.circle_area(5):.2f}")
    print(f"  add(3,4) = {MathUtils.add(3,4)}")
    print(f"  is_even(7) = {MathUtils.is_even(7)}")

    # 117 — Bank account project
    print("\n117. Advanced Bank Account:")
    bank = AdvancedBankAccount("Bob", "1234", 1000)
    print(f"  {bank.deposit(500, '1234')}")
    print(f"  {bank.withdraw(200, '0000')}")
    print(f"  {bank.withdraw(200, '1234')}")
    print(bank.statement("1234"))
    print(f"  Total accounts: {AdvancedBankAccount.total_accounts()}")

    # 118 — Library
    print("\n118. Library System:")
    lib = Library()
    lib.add_book(Book("Python Basics", "Guido", 2))
    lib.add_book(Book("Clean Code", "Martin", 1))
    lib.issue_book("Python Basics", "Alice")
    lib.issue_book("Clean Code", "Bob")
    lib.issue_book("Clean Code", "Carol")
    lib.return_book("Clean Code")
    lib.show_all()

    # 119 — Payroll
    print("\n119. Employee Payroll:")
    emp = Employee("Alice", "E001", 30000)
    emp.pay_slip()
    mgr = Manager("Bob", "M001", 50000, 10000)
    mgr.pay_slip()

    # 120 — Student result
    print("\n120. Student Result:")
    s = StudentResult("Alice", "R001")
    for sub, marks in [("Math",88),("Science",92),("English",75),("History",65)]:
        s.add_marks(sub, marks)
    s.result()

    # 121 — ATM
    print("\n121. ATM Simulation:")
    atm = ATM("5678", 5000)
    print(f"  {atm.check_balance('5678')}")
    print(f"  {atm.withdraw('5678', 1000)}")
    print(f"  {atm.withdraw('0000', 500)}")
    print(f"  {atm.change_pin('5678', '9999')}")

    # 124 — Password generator
    print("\n124. Password Generator:")
    for length in [8, 12, 16]:
        print(f"  Length {length}: {generate_password(length)}")

    # 125 — Contact book
    print("\n125. Contact Book:")
    cb = ContactBook()
    cb.add("Alice", "9876543210", "alice@email.com")
    cb.add("Bob",   "8765432109", "bob@email.com")
    cb.search("Alice")
    cb.show_all()

    # 126 — To-do list
    print("\n126. To-Do List:")
    todo = ToDoList()
    todo.add("Buy groceries")
    todo.add("Study Python")
    todo.add("Exercise")
    todo.complete(1)
    todo.show()

    # 128 — Grade calculator (demo)
    print("\n128. Grade Calculator (demo):")
    subjects = {"Math": 88, "Science": 92, "English": 75}
    total = sum(subjects.values())
    avg   = total / len(subjects)
    grade = "A+" if avg>=90 else "A" if avg>=80 else "B" if avg>=70 else "C"
    print(f"  Subjects: {subjects}")
    print(f"  Total={total}, Avg={avg:.1f}, Grade={grade}")

    # 129 — Expense tracker
    print("\n129. Expense Tracker:")
    et = ExpenseTracker()
    et.add("Rent",      5000, "Housing")
    et.add("Groceries",  800, "Food")
    et.add("Internet",   500, "Utilities")
    et.add("Movie",      300, "Entertainment")
    et.summary()

    # 130 — Inventory
    print("\n130. Inventory Management:")
    inv = Inventory()
    inv.add_item("Apples",  50, 10)
    inv.add_item("Bananas", 30, 5)
    inv.add_item("Oranges",  4, 15)
    inv.sell_item("Apples", 20)
    inv.sell_item("Bananas", 35)
    inv.low_stock()
    inv.show()
    
    
    # ============================================================
# Python Exercises 131–140
# ============================================================
import csv
import random
import hashlib
import time
import calendar
import os
import string
from datetime import datetime

# -----------------------------------------------------------
# 131. Library System (full interactive)
# -----------------------------------------------------------
class Book:
    def __init__(self, bid, title, author, copies=1):
        self.bid     = bid
        self.title   = title
        self.author  = author
        self.copies  = copies
        self.issued  = 0

    def available(self):
        return self.copies - self.issued

    def __str__(self):
        return (f"[{self.bid}] '{self.title}' by {self.author} "
                f"| Available: {self.available()}/{self.copies}")

class LibrarySystem:
    def __init__(self):
        self.books   = {}
        self.members = {}   # member_id: {name, borrowed:[bid]}

    def add_book(self, bid, title, author, copies=1):
        self.books[bid] = Book(bid, title, author, copies)
        print(f"  📚 Added: {self.books[bid]}")

    def register_member(self, mid, name):
        self.members[mid] = {"name": name, "borrowed": []}
        print(f"  👤 Registered: {name} (ID: {mid})")

    def issue_book(self, mid, bid):
        if mid not in self.members:
            print("  ❌ Member not found."); return
        if bid not in self.books:
            print("  ❌ Book not found."); return
        book = self.books[bid]
        if book.available() <= 0:
            print(f"  ❌ '{book.title}' not available."); return
        book.issued += 1
        self.members[mid]["borrowed"].append(bid)
        print(f"  ✅ '{book.title}' issued to {self.members[mid]['name']}.")

    def return_book(self, mid, bid):
        if mid not in self.members or bid not in self.members[mid]["borrowed"]:
            print("  ❌ No such issue record."); return
        self.books[bid].issued -= 1
        self.members[mid]["borrowed"].remove(bid)
        print(f"  ✅ '{self.books[bid].title}' returned.")

    def search(self, keyword):
        results = [b for b in self.books.values()
                   if keyword.lower() in b.title.lower() or
                      keyword.lower() in b.author.lower()]
        if results:
            for b in results: print(f"  {b}")
        else:
            print(f"  ❌ No results for '{keyword}'.")

    def show_catalogue(self):
        print("\n  📖 Library Catalogue:")
        for b in self.books.values():
            print(f"    {b}")

    def member_info(self, mid):
        if mid not in self.members:
            print("  ❌ Member not found."); return
        m = self.members[mid]
        borrowed_titles = [self.books[b].title for b in m["borrowed"]]
        print(f"  Member : {m['name']} (ID: {mid})")
        print(f"  Borrowed: {borrowed_titles if borrowed_titles else 'None'}")


# -----------------------------------------------------------
# 132. CSV Data Analyzer
# -----------------------------------------------------------
class CSVAnalyzer:
    def __init__(self, filename):
        self.filename = filename
        self.data     = []
        self.headers  = []
        self._load()

    def _load(self):
        try:
            with open(self.filename, "r", newline="") as f:
                reader = csv.DictReader(f)
                self.headers = reader.fieldnames or []
                self.data    = list(reader)
            print(f"  ✅ Loaded {len(self.data)} rows, {len(self.headers)} columns.")
        except FileNotFoundError:
            print(f"  ❌ '{self.filename}' not found.")

    def summary(self):
        print(f"\n  Columns : {self.headers}")
        print(f"  Rows    : {len(self.data)}")

    def column_stats(self, col):
        try:
            values = [float(row[col]) for row in self.data if row.get(col)]
            if not values:
                print(f"  No numeric data in '{col}'."); return
            print(f"  Column  : {col}")
            print(f"  Count   : {len(values)}")
            print(f"  Min     : {min(values):.2f}")
            print(f"  Max     : {max(values):.2f}")
            print(f"  Sum     : {sum(values):.2f}")
            print(f"  Average : {sum(values)/len(values):.2f}")
        except (KeyError, ValueError):
            print(f"  ❌ Column '{col}' is not numeric.")

    def filter_rows(self, col, value):
        results = [r for r in self.data if r.get(col) == value]
        print(f"  Rows where {col}='{value}': {len(results)}")
        for r in results[:5]:
            print(f"    {dict(r)}")

    def top_n(self, col, n=3):
        try:
            sorted_data = sorted(self.data, key=lambda r: float(r[col]), reverse=True)
            print(f"  Top {n} by '{col}':")
            for r in sorted_data[:n]:
                print(f"    {dict(r)}")
        except (KeyError, ValueError):
            print(f"  ❌ Cannot sort by '{col}'.")


# -----------------------------------------------------------
# 133. Simple Chatbot
# -----------------------------------------------------------
class Chatbot:
    RESPONSES = {
        ("hello","hi","hey","howdy")   : ["Hello! 👋 How can I help?",
                                           "Hi there! What's up?"],
        ("how are you","how r u")      : ["I'm doing great, thanks!",
                                           "All good! How about you?"],
        ("what is your name","who are you") : ["I'm PyBot 🤖, your Python assistant!"],
        ("bye","goodbye","exit","quit"): ["Goodbye! 👋", "See you later!"],
        ("help",)                      : ["I can chat, answer basic questions, "
                                           "and keep you company! Try asking my name."],
        ("what time is it","time")     : [datetime.now().strftime("It's %H:%M:%S")],
        ("what is python",)            : ["Python is an easy, powerful programming "
                                           "language great for beginners and experts!"],
        ("joke","tell me a joke")      : [
            "Why do Python devs wear glasses? Because they can't C# 😄",
            "Why was the computer cold? It left its Windows open! 🪟",
        ],
    }

    def __init__(self):
        self.name = "PyBot"

    def get_response(self, user_input):
        text = user_input.lower().strip()
        for keys, replies in self.RESPONSES.items():
            if any(k in text for k in keys):
                return random.choice(replies)
        return ("I'm not sure about that. Try asking something else, "
                "or type 'help' for ideas!")

    def chat(self):
        print(f"\n  🤖 {self.name}: Hi! I'm {self.name}. Type 'quit' to exit.\n")
        while True:
            user = input("  You: ").strip()
            if not user:
                continue
            response = self.get_response(user)
            print(f"  {self.name}: {response}\n")
            if any(k in user.lower() for k in ("bye","goodbye","exit","quit")):
                break


# -----------------------------------------------------------
# 134. Mini Billing System
# -----------------------------------------------------------
class BillingSystem:
    TAX_RATE     = 0.18   # 18% GST
    DISCOUNT_MAP = {500: 0.05, 1000: 0.10, 2000: 0.15}  # min_amt: discount%

    def __init__(self, shop_name="PyShop"):
        self.shop_name = shop_name
        self.cart      = []

    def add_item(self, name, qty, price):
        self.cart.append({"name": name, "qty": qty, "price": price})

    def get_discount(self, subtotal):
        discount = 0
        for threshold in sorted(self.DISCOUNT_MAP.keys(), reverse=True):
            if subtotal >= threshold:
                discount = self.DISCOUNT_MAP[threshold]
                break
        return discount

    def generate_bill(self):
        if not self.cart:
            print("  Cart is empty."); return
        subtotal = sum(i["qty"] * i["price"] for i in self.cart)
        disc_pct = self.get_discount(subtotal)
        discount = subtotal * disc_pct
        taxable  = subtotal - discount
        tax      = taxable * self.TAX_RATE
        total    = taxable + tax

        w = 38
        print(f"\n  {'='*w}")
        print(f"  {self.shop_name:^{w}}")
        print(f"  {datetime.now().strftime('%d-%m-%Y %H:%M'):^{w}}")
        print(f"  {'='*w}")
        print(f"  {'Item':<15} {'Qty':>4} {'Price':>8} {'Amount':>9}")
        print(f"  {'-'*w}")
        for item in self.cart:
            amt = item["qty"] * item["price"]
            print(f"  {item['name']:<15} {item['qty']:>4} "
                  f"₹{item['price']:>7.2f} ₹{amt:>8.2f}")
        print(f"  {'-'*w}")
        print(f"  {'Subtotal':<28} ₹{subtotal:>8.2f}")
        if disc_pct > 0:
            print(f"  {'Discount ('+str(int(disc_pct*100))+'%)':<28} -₹{discount:>7.2f}")
        print(f"  {'GST (18%)':<28} ₹{tax:>8.2f}")
        print(f"  {'='*w}")
        print(f"  {'TOTAL':<28} ₹{total:>8.2f}")
        print(f"  {'='*w}")
        print(f"  Thank you for shopping at {self.shop_name}! 🛍️\n")
        return total


# -----------------------------------------------------------
# 135. Temperature Data Analysis
# -----------------------------------------------------------
class TempAnalyzer:
    def __init__(self, data):
        """data: list of (date_str, temp_celsius)"""
        self.data = data

    def summary(self):
        temps = [t for _, t in self.data]
        print(f"  Records   : {len(temps)}")
        print(f"  Min Temp  : {min(temps):.1f}°C on "
              f"{self.data[temps.index(min(temps))][0]}")
        print(f"  Max Temp  : {max(temps):.1f}°C on "
              f"{self.data[temps.index(max(temps))][0]}")
        print(f"  Avg Temp  : {sum(temps)/len(temps):.1f}°C")

    def hot_days(self, threshold=35):
        days = [(d, t) for d, t in self.data if t >= threshold]
        print(f"  Hot days (≥{threshold}°C): {len(days)}")
        for d, t in days:
            print(f"    {d}: {t:.1f}°C")

    def cold_days(self, threshold=15):
        days = [(d, t) for d, t in self.data if t <= threshold]
        print(f"  Cold days (≤{threshold}°C): {len(days)}")
        for d, t in days:
            print(f"    {d}: {t:.1f}°C")

    def to_fahrenheit(self):
        print("  Celsius → Fahrenheit:")
        for d, t in self.data[:5]:
            f = t * 9/5 + 32
            print(f"    {d}: {t:.1f}°C = {f:.1f}°F")


# -----------------------------------------------------------
# 136. Login / Signup System
# -----------------------------------------------------------
class AuthSystem:
    DB_FILE = "users.txt"

    def __init__(self):
        self.users = {}
        self._load()

    def _hash(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def _load(self):
        try:
            with open(self.DB_FILE, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) == 3:
                        self.users[parts[0]] = {"password": parts[1], "email": parts[2]}
        except FileNotFoundError:
            pass

    def _save(self):
        with open(self.DB_FILE, "w") as f:
            for username, data in self.users.items():
                f.write(f"{username},{data['password']},{data['email']}\n")

    def signup(self, username, password, email):
        if username in self.users:
            return "❌ Username already taken."
        if len(password) < 6:
            return "❌ Password must be at least 6 characters."
        self.users[username] = {"password": self._hash(password), "email": email}
        self._save()
        return f"✅ Account created for '{username}'."

    def login(self, username, password):
        if username not in self.users:
            return "❌ Username not found."
        if self.users[username]["password"] == self._hash(password):
            return f"✅ Welcome back, {username}!"
        return "❌ Incorrect password."

    def change_password(self, username, old_pw, new_pw):
        if username not in self.users:
            return "❌ User not found."
        if self.users[username]["password"] != self._hash(old_pw):
            return "❌ Incorrect current password."
        self.users[username]["password"] = self._hash(new_pw)
        self._save()
        return "✅ Password changed successfully."


# -----------------------------------------------------------
# 137. Random Password Checker
# -----------------------------------------------------------
def check_password_strength(password):
    score  = 0
    checks = {
        "Length ≥ 8"       : len(password) >= 8,
        "Length ≥ 12"      : len(password) >= 12,
        "Uppercase letter" : any(c.isupper() for c in password),
        "Lowercase letter" : any(c.islower() for c in password),
        "Digit"            : any(c.isdigit() for c in password),
        "Special character": any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password),
    }
    print(f"\n  Password : '{password}'")
    print(f"  {'Check':<22} {'Result'}")
    print(f"  {'-'*35}")
    for check, passed in checks.items():
        score += passed
        print(f"  {check:<22} {'✅' if passed else '❌'}")

    strength = ("Very Weak" if score <= 2 else "Weak" if score <= 3
                else "Moderate" if score == 4 else "Strong" if score == 5
                else "Very Strong")
    print(f"  {'-'*35}")
    print(f"  Score    : {score}/{len(checks)}  → {strength}")
    return strength


# -----------------------------------------------------------
# 138. Stopwatch Program
# -----------------------------------------------------------
class Stopwatch:
    def __init__(self):
        self.start_time = None
        self.laps       = []
        self.running    = False

    def start(self):
        if not self.running:
            self.start_time = time.time()
            self.running    = True
            print("  ▶️  Stopwatch started.")

    def lap(self):
        if self.running:
            elapsed = time.time() - self.start_time
            self.laps.append(elapsed)
            print(f"  🏁 Lap {len(self.laps)}: {elapsed:.3f}s")

    def stop(self):
        if self.running:
            total = time.time() - self.start_time
            self.running = False
            print(f"  ⏹  Stopped. Total time: {total:.3f}s")
            return total

    def reset(self):
        self.start_time = None
        self.laps       = []
        self.running    = False
        print("  🔄 Stopwatch reset.")

    def show_laps(self):
        if not self.laps:
            print("  No laps recorded.")
        for i, t in enumerate(self.laps, 1):
            diff = t - self.laps[i-2] if i > 1 else t
            print(f"  Lap {i}: {t:.3f}s  (+{diff:.3f}s)")


# -----------------------------------------------------------
# 139. Calendar Generator
# -----------------------------------------------------------
def print_calendar(year, month):
    print(f"\n  {calendar.month_name[month]} {year}")
    print(f"  {'Mo Tu We Th Fr Sa Su'}")
    print(f"  {'-'*20}")
    cal = calendar.monthcalendar(year, month)
    for week in cal:
        row = ""
        for day in week:
            row += f"  {day:2}" if day != 0 else "   "
        print(row)

def year_calendar(year):
    print(f"\n  📅 Calendar for {year}")
    for month in range(1, 13):
        print_calendar(year, month)
        print()

def days_between(date1_str, date2_str):
    d1 = datetime.strptime(date1_str, "%Y-%m-%d")
    d2 = datetime.strptime(date2_str, "%Y-%m-%d")
    diff = abs((d2 - d1).days)
    print(f"  Days between {date1_str} and {date2_str}: {diff} days")
    return diff


# -----------------------------------------------------------
# 140. Dice Simulator
# -----------------------------------------------------------
class DiceSimulator:
    def __init__(self, sides=6):
        self.sides   = sides
        self.history = []

    def roll(self, num_dice=1):
        results = [random.randint(1, self.sides) for _ in range(num_dice)]
        self.history.extend(results)
        total = sum(results)
        print(f"  🎲 Rolled {num_dice}d{self.sides}: {results}  → Total: {total}")
        return results

    def stats(self):
        if not self.history:
            print("  No rolls yet."); return
        freq = {i: self.history.count(i) for i in range(1, self.sides+1)}
        print(f"\n  Rolls so far: {len(self.history)}")
        print(f"  Average     : {sum(self.history)/len(self.history):.2f}")
        print(f"  Frequency:")
        for face, count in freq.items():
            bar = "█" * count
            print(f"    {face}: {bar} ({count})")


# ============================================================
# Demo
# ============================================================
if __name__ == "__main__":
    print("=" * 45)

    # 131 — Library System
    print("131. Library System:")
    lib = LibrarySystem()
    lib.add_book("B001", "Python Basics",    "Guido",   2)
    lib.add_book("B002", "Clean Code",       "Martin",  1)
    lib.add_book("B003", "Data Structures",  "Cormen",  3)
    lib.register_member("M001", "Alice")
    lib.register_member("M002", "Bob")
    lib.issue_book("M001", "B001")
    lib.issue_book("M002", "B002")
    lib.issue_book("M001", "B002")   # should fail
    lib.return_book("M002", "B002")
    lib.search("python")
    lib.show_catalogue()
    lib.member_info("M001")

    # 132 — CSV Analyzer
    print("\n132. CSV Data Analyzer:")
    sample_csv = "sample_data.csv"
    with open(sample_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["Name","Age","Score","City"])
        w.writeheader()
        w.writerows([
            {"Name":"Alice","Age":"20","Score":"88","City":"Delhi"},
            {"Name":"Bob",  "Age":"22","Score":"75","City":"Mumbai"},
            {"Name":"Carol","Age":"21","Score":"92","City":"Delhi"},
            {"Name":"Dave", "Age":"23","Score":"65","City":"Chennai"},
            {"Name":"Eve",  "Age":"20","Score":"95","City":"Mumbai"},
        ])
    analyzer = CSVAnalyzer(sample_csv)
    analyzer.summary()
    analyzer.column_stats("Score")
    analyzer.column_stats("Age")
    analyzer.filter_rows("City", "Delhi")
    analyzer.top_n("Score", 3)
    os.remove(sample_csv)

    # 133 — Chatbot (demo without input)
    print("\n133. Chatbot Demo:")
    bot = Chatbot()
    for msg in ["hello", "what is your name", "tell me a joke",
                "what is python", "what time is it", "bye"]:
        print(f"  You : {msg}")
        print(f"  Bot : {bot.get_response(msg)}")

    # 134 — Billing System
    print("\n134. Mini Billing System:")
    bill = BillingSystem("PyMart")
    bill.add_item("Rice",    2,  55.00)
    bill.add_item("Milk",    3,  60.00)
    bill.add_item("Bread",   1,  45.00)
    bill.add_item("Chicken", 1, 350.00)
    bill.add_item("Eggs",   12,  10.00)
    bill.generate_bill()

    # 135 — Temperature Analysis
    print("135. Temperature Analysis:")
    temp_data = [
        ("01-Jun", 32.5), ("02-Jun", 38.1), ("03-Jun", 29.0),
        ("04-Jun", 41.3), ("05-Jun", 36.7), ("06-Jun", 13.2),
        ("07-Jun", 27.8), ("08-Jun", 14.9), ("09-Jun", 39.0),
    ]
    ta = TempAnalyzer(temp_data)
    ta.summary()
    ta.hot_days(36)
    ta.cold_days(15)
    ta.to_fahrenheit()

    # 136 — Login/Signup
    print("\n136. Login / Signup System:")
    auth = AuthSystem()
    print(f"  {auth.signup('alice', 'Pass@123', 'alice@email.com')}")
    print(f"  {auth.signup('alice', 'Other123', 'x@y.com')}")
    print(f"  {auth.login('alice', 'Pass@123')}")
    print(f"  {auth.login('alice', 'wrongpass')}")
    print(f"  {auth.change_password('alice', 'Pass@123', 'New@456')}")
    print(f"  {auth.login('alice', 'New@456')}")
    if os.path.exists("users.txt"): os.remove("users.txt")

    # 137 — Password Checker
    print("\n137. Password Strength Checker:")
    for pw in ["abc", "password", "Pass1234", "P@ss12345!"]:
        check_password_strength(pw)

    # 138 — Stopwatch
    print("\n138. Stopwatch:")
    sw = Stopwatch()
    sw.start()
    time.sleep(0.1); sw.lap()
    time.sleep(0.1); sw.lap()
    time.sleep(0.1); sw.stop()
    sw.show_laps()

    # 139 — Calendar
    print("\n139. Calendar Generator:")
    print_calendar(2025, 8)
    days_between("2025-01-01", "2025-12-31")

    # 140 — Dice Simulator
    print("\n140. Dice Simulator:")
    dice = DiceSimulator(6)
    for _ in range(5):
        dice.roll(2)
    dice.stats()
    
    # 141 - Implement stack using list 
    class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    # 142 - Implement queue 
    class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    # 143 - Binary Search 
    def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1  # Not found

# Recursive version
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1
    
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
    
    # 144 - Linear Search 
    def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1  # Not found

     # 145 - Sorting algorithms 
     # Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

    # 146 - Matrix addition/multiplication 
    def matrix_addition(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return None  # Matrices must have same dimensions
    
    result = [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
    return result

def matrix_multiplication(A, B):
    if len(A[0]) != len(B):
        return None  # Invalid dimensions
    
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    
    return result

    # 147 - Transpose Matrix 
    def transpose_matrix(matrix):
    if not matrix:
        return []
    
    rows, cols = len(matrix), len(matrix[0])
    transposed = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
    return transposed

# Alternative using zip
def transpose_matrix_zip(matrix):
    return list(zip(*matrix))

    # 148 - Sparse matrix representation 
    class SparseMatrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.elements = {}  # Dictionary: (row, col) -> value
    
    def set(self, row, col, value):
        if value != 0:
            self.elements[(row, col)] = value
        elif (row, col) in self.elements:
            del self.elements[(row, col)]
    
    def get(self, row, col):
        return self.elements.get((row, col), 0)
    
    def to_dense(self):
        dense = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        for (row, col), value in self.elements.items():
            dense[row][col] = value
        return dense
    
    @staticmethod
    def from_dense(matrix):
        rows, cols = len(matrix), len(matrix[0])
        sparse = SparseMatrix(rows, cols)
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] != 0:
                    sparse.set(i, j, matrix[i][j])
        return sparse

# Compact representation (COO format)
def to_coo_format(matrix):
    coo = []
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] != 0:
                coo.append((i, j, matrix[i][j]))
    return coo

    # 149 - Prime Sieve 
    def sieve_of_eratosthenes(n):
    """Return list of all primes up to n"""
    if n < 2:
        return []
    
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    
    return [i for i in range(2, n + 1) if is_prime[i]]

# Optimized sieve with generator
def prime_generator(n):
    """Generate primes up to n using sieve"""
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    
    for i in range(2, n + 1):
        if sieve[i]:
            yield i
            
    # 150 - Caesar Cipher Encryption 
    def caesar_encrypt(text, shift):
    """Encrypt text using Caesar cipher with given shift"""
    result = ""
    
    for char in text:
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            result += char  # Keep non-alphabetic characters
    
    return result

def caesar_decrypt(text, shift):
    """Decrypt text encrypted with Caesar cipher"""
    return caesar_encrypt(text, -shift)

def caesar_bruteforce(encrypted_text):
    """Try all possible shifts to decrypt"""
    results = []
    for shift in range(26):
        decrypted = caesar_encrypt(encrypted_text, -shift)
        results.append((shift, decrypted))
    return results

# Example usage
def caesar_cipher_demo():
    original = "Hello, World!"
    shift = 3
    
    encrypted = caesar_encrypt(original, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    
    print(f"Original: {original}")
    print(f"Encrypted: {encrypted}")
    print
    
    """
╔══════════════════════════════════════════════════════════════════╗
║         PYTHON PROGRAMS: TOPICS 151 - 160                       ║
║         All-in-one file with distinctive section boundaries     ║
╚══════════════════════════════════════════════════════════════════╝
"""

import re
import json
import os
import sqlite3
import string
import csv
import io

# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 151: PASSWORD STRENGTH CHECKER  ░░░
# ════════════════════════════════════════════════════════════════════

def check_password_strength(password):
    """
    Checks password strength based on:
    - Length >= 8
    - Contains uppercase letter
    - Contains lowercase letter
    - Contains digit
    - Contains special character
    Returns: score (0-5), label, and suggestions
    """
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        suggestions.append("Add uppercase letters (A-Z).")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        suggestions.append("Add lowercase letters (a-z).")

    if re.search(r'\d', password):
        score += 1
    else:
        suggestions.append("Add at least one digit (0-9).")

    if re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]', password):
        score += 1
    else:
        suggestions.append("Add special characters (!@#$% etc.).")

    labels = {0: "Very Weak", 1: "Weak", 2: "Fair", 3: "Good", 4: "Strong", 5: "Very Strong"}
    return score, labels[score], suggestions

def run_topic_151():
    print("\n" + "="*60)
    print("  TOPIC 151: PASSWORD STRENGTH CHECKER")
    print("="*60)

    test_passwords = ["abc", "password", "Password1", "P@ssw0rd!", "Tr0ub4dor&3"]
    for pwd in test_passwords:
        score, label, tips = check_password_strength(pwd)
        print(f"\nPassword : {pwd}")
        print(f"Score    : {score}/5  →  {label}")
        if tips:
            print(f"Tips     : {'; '.join(tips)}")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 152: JSON READ / WRITE  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_152():
    print("\n" + "="*60)
    print("  TOPIC 152: JSON READ / WRITE")
    print("="*60)

    # --- Write JSON ---
    data = {
        "students": [
            {"id": 1, "name": "Alice", "grade": "A"},
            {"id": 2, "name": "Bob",   "grade": "B+"},
            {"id": 3, "name": "Carol", "grade": "A-"},
        ]
    }
    filepath = "students.json"

    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)
    print(f"\n[WRITE] JSON written to '{filepath}'")
    print(json.dumps(data, indent=4))

    # --- Read JSON ---
    with open(filepath, "r") as f:
        loaded = json.load(f)
    print(f"\n[READ] JSON read back from '{filepath}'")
    for s in loaded["students"]:
        print(f"  ID={s['id']}  Name={s['name']}  Grade={s['grade']}")

    os.remove(filepath)  # cleanup


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 153: WEB SCRAPING BASICS (No external libs)  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_153():
    print("\n" + "="*60)
    print("  TOPIC 153: WEB SCRAPING BASICS")
    print("="*60)

    # Simulated HTML to avoid external dependencies
    sample_html = """
    <html>
      <body>
        <h1>Tech News</h1>
        <article>
          <h2>Python 4.0 Released</h2>
          <p class="author">By Alice</p>
          <p>Python continues to dominate...</p>
        </article>
        <article>
          <h2>AI Takes Over Cloud Computing</h2>
          <p class="author">By Bob</p>
          <p>Machine learning workloads are growing...</p>
        </article>
        <a href="https://example.com/page1">Next Page</a>
        <a href="https://example.com/about">About</a>
      </body>
    </html>
    """

    print("\n[CONCEPT] In real scraping you would use:")
    print("  import requests")
    print("  from bs4 import BeautifulSoup")
    print("  html = requests.get(url).text")
    print("  soup = BeautifulSoup(html, 'html.parser')\n")

    print("[DEMO] Parsing simulated HTML with regex (no external libs):\n")

    # Extract headings
    headings = re.findall(r'<h2>(.*?)</h2>', sample_html)
    print("  Article Titles:")
    for h in headings:
        print(f"    - {h}")

    # Extract links
    links = re.findall(r'href="(https?://[^"]+)"', sample_html)
    print("\n  Links Found:")
    for link in links:
        print(f"    - {link}")

    # Extract authors
    authors = re.findall(r'class="author">(.*?)</p>', sample_html)
    print("\n  Authors:")
    for a in authors:
        print(f"    - {a}")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 154: API REQUEST USING requests (simulated)  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_154():
    print("\n" + "="*60)
    print("  TOPIC 154: API REQUEST USING requests")
    print("="*60)

    print("""
[CONCEPT] Real API call using the 'requests' library:

    import requests

    # GET request
    response = requests.get("https://api.example.com/users")
    print(response.status_code)      # 200
    data = response.json()

    # POST request with JSON body
    payload = {"name": "Alice", "age": 25}
    response = requests.post(
        "https://api.example.com/users",
        json=payload,
        headers={"Authorization": "Bearer YOUR_TOKEN"}
    )

    # Handling errors
    if response.status_code == 200:
        print(response.json())
    else:
        print(f"Error: {response.status_code}")
""")

    # Simulate a JSON API response
    simulated_response = {
        "status": 200,
        "data": [
            {"id": 1, "name": "Alice",   "email": "alice@example.com"},
            {"id": 2, "name": "Bob",     "email": "bob@example.com"},
        ]
    }

    print("[DEMO] Simulated API response (no network required):\n")
    print(f"  Status Code : {simulated_response['status']}")
    print("  Users       :")
    for user in simulated_response["data"]:
        print(f"    {user['id']}. {user['name']} — {user['email']}")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 155: SQLite DATABASE CRUD APP  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_155():
    print("\n" + "="*60)
    print("  TOPIC 155: SQLite DATABASE CRUD APP")
    print("="*60)

    DB = ":memory:"  # In-memory DB (no file created)
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    # CREATE
    cur.execute("""
        CREATE TABLE students (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            name  TEXT NOT NULL,
            marks INTEGER
        )
    """)
    conn.commit()
    print("\n[CREATE] Table 'students' created.")

    # INSERT
    records = [("Alice", 91), ("Bob", 78), ("Carol", 85), ("David", 62)]
    cur.executemany("INSERT INTO students (name, marks) VALUES (?, ?)", records)
    conn.commit()
    print(f"[INSERT] {len(records)} records inserted.")

    # READ
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    print("\n[READ] All students:")
    print(f"  {'ID':<5} {'Name':<10} {'Marks'}")
    print(f"  {'-'*25}")
    for row in rows:
        print(f"  {row[0]:<5} {row[1]:<10} {row[2]}")

    # UPDATE
    cur.execute("UPDATE students SET marks = ? WHERE name = ?", (95, "Bob"))
    conn.commit()
    cur.execute("SELECT marks FROM students WHERE name = 'Bob'")
    print(f"\n[UPDATE] Bob's marks updated to: {cur.fetchone()[0]}")

    # DELETE
    cur.execute("DELETE FROM students WHERE marks < 70")
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM students")
    print(f"[DELETE] Removed students with marks < 70. Remaining: {cur.fetchone()[0]}")

    conn.close()


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 156: REGEX EMAIL VALIDATION  ░░░
# ════════════════════════════════════════════════════════════════════

def is_valid_email(email):
    """
    Validates email using regex:
    - Local part: letters, digits, dots, hyphens, underscores
    - @ symbol
    - Domain: letters, digits, dots, hyphens
    - TLD: 2-6 letters
    """
    pattern = r'^[a-zA-Z0-9._\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,6}$'
    return bool(re.match(pattern, email))

def run_topic_156():
    print("\n" + "="*60)
    print("  TOPIC 156: REGEX EMAIL VALIDATION")
    print("="*60)

    test_emails = [
        "user@example.com",
        "first.last@domain.org",
        "invalid-email",
        "@nodomain.com",
        "missing@.com",
        "valid123@sub.domain.co.in",
        "spaces in@email.com",
        "double@@sign.com",
    ]

    print(f"\n  {'Email':<35} {'Valid?'}")
    print(f"  {'-'*45}")
    for email in test_emails:
        status = "✓ Valid" if is_valid_email(email) else "✗ Invalid"
        print(f"  {email:<35} {status}")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 157: PANDAS CSV ANALYSIS (simulated without pandas)  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_157():
    print("\n" + "="*60)
    print("  TOPIC 157: PANDAS CSV ANALYSIS")
    print("="*60)

    print("""
[CONCEPT] With Pandas installed:

    import pandas as pd

    df = pd.read_csv("data.csv")
    print(df.head())
    print(df.describe())
    print(df["marks"].mean())
    print(df.groupby("dept")["marks"].mean())
    df_sorted = df.sort_values("marks", ascending=False)
    df.to_csv("output.csv", index=False)
""")

    # Simulate CSV with Python's csv module
    csv_data = """name,department,marks,grade
Alice,CS,91,A
Bob,IT,78,B
Carol,CS,85,A-
David,IT,62,C
Eve,CS,95,A+
Frank,IT,88,A
Grace,CS,73,B-
"""
    print("[DEMO] CSV Analysis without Pandas (using csv module):\n")

    reader = csv.DictReader(io.StringIO(csv_data))
    rows = list(reader)

    marks = [int(r["marks"]) for r in rows]
    print(f"  Total students : {len(rows)}")
    print(f"  Average marks  : {sum(marks)/len(marks):.2f}")
    print(f"  Highest marks  : {max(marks)}")
    print(f"  Lowest marks   : {min(marks)}")

    # Group by department
    depts = {}
    for r in rows:
        dept = r["department"]
        depts.setdefault(dept, []).append(int(r["marks"]))

    print("\n  Department-wise average:")
    for dept, m in depts.items():
        print(f"    {dept}: {sum(m)/len(m):.2f}")

    # Top 3 students
    top3 = sorted(rows, key=lambda x: int(x["marks"]), reverse=True)[:3]
    print("\n  Top 3 students:")
    for i, r in enumerate(top3, 1):
        print(f"    {i}. {r['name']} — {r['marks']} ({r['grade']})")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 158: MATPLOTLIB GRAPH PLOTTING (simulated)  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_158():
    print("\n" + "="*60)
    print("  TOPIC 158: MATPLOTLIB GRAPH PLOTTING")
    print("="*60)

    print("""
[CONCEPT] With Matplotlib installed:

    import matplotlib.pyplot as plt

    # Line plot
    plt.plot([1,2,3,4], [10,20,25,30], marker='o')
    plt.title("Sales Over Months")
    plt.xlabel("Month"); plt.ylabel("Sales")
    plt.show()

    # Bar chart
    plt.bar(["CS","IT","Mech"], [85, 78, 72])
    plt.title("Dept. Average Marks")
    plt.show()

    # Histogram
    import numpy as np
    data = np.random.randn(1000)
    plt.hist(data, bins=30, color='steelblue')
    plt.show()

    # Scatter plot
    plt.scatter([1,2,3,4,5], [5,3,8,2,9], color='red')
    plt.show()

    # Pie chart
    plt.pie([30,40,30], labels=["A","B","C"], autopct="%1.1f%%")
    plt.show()
""")

    # ASCII bar chart as visual demo
    print("[DEMO] ASCII Bar Chart — Department Average Marks:\n")
    data = {"CS": 86, "IT": 76, "Mech": 71, "Civil": 68}
    max_val = max(data.values())
    for dept, val in data.items():
        bar = "█" * int((val / max_val) * 30)
        print(f"  {dept:<6} {bar} {val}")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 159: TKINTER GUI CALCULATOR (simulated)  ░░░
# ════════════════════════════════════════════════════════════════════

def run_topic_159():
    print("\n" + "="*60)
    print("  TOPIC 159: TKINTER GUI CALCULATOR")
    print("="*60)

    print("""
[CONCEPT] Tkinter GUI Calculator code:

    import tkinter as tk

    def click(val):
        entry.insert(tk.END, val)

    def calculate():
        try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(0, "Error")

    def clear():
        entry.delete(0, tk.END)

    root = tk.Tk()
    root.title("Calculator")

    entry = tk.Entry(root, width=20, font=("Arial", 18), justify="right")
    entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

    buttons = [
        '7','8','9','/',
        '4','5','6','*',
        '1','2','3','-',
        '0','.','=','+',
    ]

    row, col = 1, 0
    for b in buttons:
        cmd = calculate if b == '=' else lambda v=b: click(v)
        tk.Button(root, text=b, width=5, height=2,
                  command=cmd).grid(row=row, column=col)
        col += 1
        if col == 4:
            col = 0
            row += 1

    tk.Button(root, text='C', width=22, height=2,
              command=clear).grid(row=row, column=0, columnspan=4)

    root.mainloop()
""")

    # Console-based calculator as functional demo
    print("[DEMO] Console-based calculator (same logic, no GUI needed):\n")
    test_cases = ["3 + 5", "10 - 4", "6 * 7", "15 / 3", "2 ** 8", "100 / 0"]
    for expr in test_cases:
        try:
            result = eval(expr)
            print(f"  {expr:<15} = {result}")
        except ZeroDivisionError:
            print(f"  {expr:<15} = Error: Division by zero")


# ════════════════════════════════════════════════════════════════════
# ░░░  TOPIC 160: MINI PROJECT — STUDENT MANAGEMENT SYSTEM  ░░░
# ════════════════════════════════════════════════════════════════════

class StudentManagementSystem:
    """
    A simple in-memory Student Management System.
    Supports: Add, View, Search, Update, Delete, Report
    """

    def __init__(self):
        self.students = {}
        self.next_id = 1

    def add_student(self, name, age, dept, marks):
        sid = f"S{self.next_id:03d}"
        self.students[sid] = {
            "name":  name,
            "age":   age,
            "dept":  dept,
            "marks": marks,
            "grade": self._get_grade(marks),
        }
        self.next_id += 1
        return sid

    def _get_grade(self, marks):
        if marks >= 90: return "A+"
        elif marks >= 80: return "A"
        elif marks >= 70: return "B"
        elif marks >= 60: return "C"
        elif marks >= 50: return "D"
        else: return "F"

    def view_all(self):
        print(f"\n  {'ID':<6} {'Name':<12} {'Age':<5} {'Dept':<8} {'Marks':<7} {'Grade'}")
        print(f"  {'-'*48}")
        for sid, s in self.students.items():
            print(f"  {sid:<6} {s['name']:<12} {s['age']:<5} {s['dept']:<8} {s['marks']:<7} {s['grade']}")

    def search(self, name):
        results = [(sid, s) for sid, s in self.students.items()
                   if name.lower() in s["name"].lower()]
        return results

    def update_marks(self, sid, new_marks):
        if sid in self.students:
            self.students[sid]["marks"] = new_marks
            self.students[sid]["grade"] = self._get_grade(new_marks)
            return True
        return False

    def delete_student(self, sid):
        return self.students.pop(sid, None) is not None

    def report(self):
        all_marks = [s["marks"] for s in self.students.values()]
        if not all_marks:
            print("  No data.")
            return
        print(f"\n  Total Students : {len(all_marks)}")
        print(f"  Average Marks  : {sum(all_marks)/len(all_marks):.2f}")
        print(f"  Highest        : {max(all_marks)}")
        print(f"  Lowest         : {min(all_marks)}")

        by_dept = {}
        for s in self.students.values():
            by_dept.setdefault(s["dept"], []).append(s["marks"])
        print("\n  Department Summary:")
        for dept, marks in sorted(by_dept.items()):
            print(f"    {dept:<8} | Avg: {sum(marks)/len(marks):.1f} | Count: {len(marks)}")


def run_topic_160():
    print("\n" + "="*60)
    print("  TOPIC 160: MINI PROJECT — STUDENT MANAGEMENT SYSTEM")
    print("="*60)

    sms = StudentManagementSystem()

    # Add students
    sms.add_student("Alice",   20, "CS",   91)
    sms.add_student("Bob",     21, "IT",   78)
    sms.add_student("Carol",   22, "CS",   85)
    sms.add_student("David",   20, "Mech", 62)
    sms.add_student("Eve",     21, "IT",   95)
    sms.add_student("Frank",   23, "Mech", 55)
    sms.add_student("Grace",   22, "CS",   73)
    print("\n[ADD] 7 students added.")

    # View all
    print("\n[VIEW ALL]")
    sms.view_all()

    # Search
    results = sms.search("al")
    print(f"\n[SEARCH] Results for 'al': {[r[1]['name'] for r in results]}")

    # Update
    sms.update_marks("S002", 88)
    print("\n[UPDATE] Bob's marks updated to 88.")

    # Delete
    sms.delete_student("S006")
    print("[DELETE] Frank removed.")

    # Final view
    print("\n[VIEW ALL after updates]")
    sms.view_all()

    # Report
    print("\n[REPORT]")
    sms.report()


# ════════════════════════════════════════════════════════════════════
# ░░░  MAIN RUNNER  ░░░
# ════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════╗
║      RUNNING ALL TOPICS: 151 → 160                              ║
╚══════════════════════════════════════════════════════════════════╝""")

    run_topic_151()
    run_topic_152()
    run_topic_153()
    run_topic_154()
    run_topic_155()
    run_topic_156()
    run_topic_157()
    run_topic_158()
    run_topic_159()
    run_topic_160()

    print("\n" + "="*60)
    print("  ALL TOPICS COMPLETED SUCCESSFULLY")
    print("="*60 + "\n")
    

    
    
    
    
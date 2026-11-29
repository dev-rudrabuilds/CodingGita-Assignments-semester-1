
# Q1
def display_welcome():
    print("================================")
    print("   Welcome to Python Programming")
    print("       Let's learn Functions!")
    print("================================")

display_welcome()
display_welcome()
display_welcome()


# Q2
def display_student_card(name, age, course):
    print("+--------------------------------+")
    print("|         STUDENT CARD           |")
    print("+--------------------------------+")
    print("| Name  :", name)
    print("| Age   :", age)
    print("| Course:", course)
    print("+--------------------------------+")

display_student_card("Rahul", 18, "B.Tech")
display_student_card("Priya", 19, "BCA")
display_student_card("Aman", 20, "B.Sc")


# Q3
def calculate_square(number):
    print("Square:", number * number)

def calculate_cube(number):
    print("Cube:", number * number * number)

def calculate_double(number):
    print("Double:", number * 2)

calculate_square(4)
calculate_cube(4)
calculate_double(4)


# Q4
def calculate_simple_interest(principal, rate, time):
    si = (principal * rate * time) / 100
    amount = principal + si
    print("Principal:", principal)
    print("Rate:", rate, "%")
    print("Time:", time, "years")
    print("Simple Interest:", si)
    print("Total Amount:", amount)

calculate_simple_interest(5000, 5, 2)
calculate_simple_interest(10000, 7, 3)
calculate_simple_interest(2500, 4, 1)


# Q5
def check_even_odd(number):
    if number % 2 == 0:
        print(number, "is an Even number.")
    else:
        print(number, "is an Odd number.")

check_even_odd(12)
check_even_odd(7)
check_even_odd(0)
check_even_odd(-5)


# Q6
def find_largest(number_1, number_2):
    if number_1 > number_2:
        return number_1
    else:
        return number_2

result = find_largest(25, 40)
print("Largest number:", result)

print("Largest number:", find_largest(90, 15))
print("Largest number:", find_largest(12, 12))
print("Largest number:", find_largest(-5, -2))


# Q7
def celsius_to_fahrenheit(celsius):
    return (9 / 5) * celsius + 32

def fahrenheit_to_celsius(fahrenheit):
    return (5 / 9) * (fahrenheit - 32)

print(celsius_to_fahrenheit(0))
print(celsius_to_fahrenheit(25))
print(celsius_to_fahrenheit(100))

print(fahrenheit_to_celsius(32))
print(fahrenheit_to_celsius(68))
print(fahrenheit_to_celsius(98.6))


# Q8
def calculate_sum_1(a, b):
    print(a + b)

def calculate_sum_2(a, b):
    return a + b

result_1 = calculate_sum_1(10, 20)
result_2 = calculate_sum_2(10, 20)

print("Result from first function:", result_1)
print("Result from second function:", result_2)

result_1 = calculate_sum_1(5, 7)
result_2 = calculate_sum_2(5, 7)

print("Result from first function:", result_1)
print("Result from second function:", result_2)

result_1 = calculate_sum_1(100, 250)
result_2 = calculate_sum_2(100, 250)

print("Result from first function:", result_1)
print("Result from second function:", result_2)


# Q9
def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
    total = mark_1 + mark_2 + mark_3 + mark_4 + mark_5
    percentage = total / 5
    return total, percentage

total, percentage = calculate_result(75, 80, 65, 90, 70)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

total, percentage = calculate_result(50, 60, 55, 65, 70)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

total, percentage = calculate_result(100, 95, 90, 85, 80)
print("Total Marks:", total)
print("Percentage:", percentage, "%")


# Q10
def rectangle_details(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter

area, perimeter = rectangle_details(10, 5)
print("Area:", area)
print("Perimeter:", perimeter)

area, perimeter = rectangle_details(8, 4)
print("Area:", area)
print("Perimeter:", perimeter)

area, perimeter = rectangle_details(7, 7)
print("Area:", area)
print("Perimeter:", perimeter)


# Q11
def greet_user(name, message="Welcome to Python!"):
    print("Hello", name + "!")
    print(message)

greet_user("Rahul", "Good Morning!")
print()
greet_user("Priya")
print()
greet_user("Aman", message="Keep Learning!")
print()
greet_user("Neha")


# Q12
def calculate_electricity_bill(units, rate=7):
    return units * rate

bill_1 = calculate_electricity_bill(100)
bill_2 = calculate_electricity_bill(100, 8)
bill_3 = calculate_electricity_bill(rate=6, units=100)

print("Bill 1:", bill_1)
print("Bill 2:", bill_2)
print("Bill 3:", bill_3)

print(calculate_electricity_bill(150, 8))
print(calculate_electricity_bill(200, 6))


# Q13
def calculate_salary(basic_salary, bonus=2000, deduction=500):
    return basic_salary + bonus - deduction

print(calculate_salary(25000))
print(calculate_salary(25000, 3000))
print(calculate_salary(25000, 3000, 1000))
print(calculate_salary(basic_salary=25000, deduction=800, bonus=4000))


# Q14
def count_digits(number):
    number = abs(number)
    count = 0

    if number == 0:
        return 1

    while number > 0:
        number = number // 10
        count = count + 1

    return count

print("Total digits:", count_digits(7))
print("Total digits:", count_digits(4826))
print("Total digits:", count_digits(90000))
print("Total digits:", count_digits(0))


# Q15
def sum_of_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        digit = number % 10
        total = total + digit
        number = number // 10

    return total

print("Sum of digits:", sum_of_digits(123))
print("Sum of digits:", sum_of_digits(482))
print("Sum of digits:", sum_of_digits(9005))
print("Sum of digits:", sum_of_digits(7))


# Q16
def reverse_number(number):
    number = abs(number)
    reverse = 0

    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10

    return reverse

print("Reversed number:", reverse_number(123))
print("Reversed number:", reverse_number(4826))
print("Reversed number:", reverse_number(900))
print("Reversed number:", reverse_number(7))


# Q17
def is_palindrome(number):
    if number < 0:
        return False

    original = number
    reverse = 0

    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10

    return original == reverse

print(is_palindrome(121))
print(is_palindrome(1331))
print(is_palindrome(123))
print(is_palindrome(7))


# Q18
def is_prime(number):
    if number <= 1:
        return False

    i = 2

    while i < number:
        if number % i == 0:
            return False
        i = i + 1

    return True

print(is_prime(2))
print(is_prime(17))
print(is_prime(21))
print(is_prime(1))
print(is_prime(0))


# Q19
def display_primes(start, end):
    count = 0
    print("Prime numbers:", end=" ")

    for number in range(start, end + 1):
        if number > 1:
            prime = True
            i = 2

            while i < number:
                if number % i == 0:
                    prime = False
                    break
                i = i + 1

            if prime:
                print(number, end=" ")
                count = count + 1

    if count == 0:
        print("No prime numbers", end="")

    print()
    print("Total prime numbers:", count)

display_primes(1, 10)
display_primes(10, 30)
display_primes(20, 25)
display_primes(14, 16)


# Q20
def display_student_report(name, mark_1, mark_2, mark_3):
    total = mark_1 + mark_2 + mark_3
    percentage = (total / 300) * 100

    if percentage >= 40:
        result = "PASS"
    else:
        result = "FAIL"

    print("================================")
    print("         STUDENT REPORT")
    print("================================")
    print("Name       :", name)
    print("Subject 1  :", mark_1)
    print("Subject 2  :", mark_2)
    print("Subject 3  :", mark_3)
    print("--------------------------------")
    print("Total      :", total, "/ 300")
    print("Percentage :", round(percentage, 2), "%")
    print("Result     :", result)
    print("================================")

display_student_report("Rahul", 75, 80, 65)
display_student_report("Priya", 35, 45, 40)
display_student_report("Aman", 20, 30, 25)
display_student_report("Neha", 100, 100, 100)

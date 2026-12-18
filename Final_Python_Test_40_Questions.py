# FINAL PYTHON TEST - QUESTIONS WITH SOLUTIONS
# Beginner-friendly student version
# Run one question at a time, or run the complete file.
# Change the sample values to practise with your own inputs.


# Question 1: Reverse a number without converting it into a string.
num = 12345
temp = num
reverse = 0
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10
print("Reverse:", reverse)


# Question 2: Check whether a number is a palindrome.
num = 121
temp = num
reverse = 0
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10
if num == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")


# Question 3: Check whether a number is an Armstrong number.
num = 153
temp = num
power = len(str(num))
total = 0
while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10
if total == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")


# Question 4: Find the factorial of a number using a loop.
num = 5
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print("Factorial:", factorial)


# Question 5: Generate the Fibonacci series up to N terms.
n = 10
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()


# Question 6: Check whether a number is prime.
num = 17
if num <= 1:
    print("Not a prime number")
else:
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime number")
    else:
        print("Not a prime number")


# Question 7: Print all prime numbers between 1 and 100.
for num in range(2, 101):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
print()


# Question 8: Find the GCD and LCM of two numbers.
a = 12
b = 18
x, y = a, b
while y != 0:
    x, y = y, x % y
gcd = x
lcm = (a * b) // gcd
print("GCD:", gcd)
print("LCM:", lcm)


# Question 9: Reverse a string without using slicing.
text = "python"
reverse = ""
for char in text:
    reverse = char + reverse
print("Reversed string:", reverse)


# Question 10: Check whether a string is a palindrome.
text = "madam"
reverse = ""
for char in text:
    reverse = char + reverse
if text == reverse:
    print("Palindrome string")
else:
    print("Not a palindrome string")


# Question 11: Count vowels, consonants, digits and special characters.
text = "Hello123!"
vowels = 0
consonants = 0
digits = 0
special = 0
for char in text:
    if char.isalpha():
        if char.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1
    elif char.isdigit():
        digits += 1
    else:
        special += 1
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Special characters:", special)


# Question 12: Find the frequency of each character in a string.
text = "programming"
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1
print(frequency)


# Question 13: Find the first non-repeating character in a string.
text = "swiss"
found = False
for char in text:
    if text.count(char) == 1:
        print("First non-repeating character:", char)
        found = True
        break
if not found:
    print("No non-repeating character")


# Question 14: Remove duplicate characters from a string.
text = "programming"
result = ""
for char in text:
    if char not in result:
        result += char
print("After removing duplicates:", result)


# Question 15: Check whether two strings are anagrams.
text1 = "listen"
text2 = "silent"
if sorted(text1.replace(" ", "").lower()) == sorted(text2.replace(" ", "").lower()):
    print("Anagrams")
else:
    print("Not anagrams")


# Question 16: Find the longest word in a sentence.
sentence = "Python is a powerful programming language"
words = sentence.split()
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print("Longest word:", longest)


# Question 17: Find the second-largest element without using sort().
numbers = [10, 20, 4, 45, 99, 99]
largest = second = None
for num in numbers:
    if largest is None or num > largest:
        second = largest
        largest = num
    elif num != largest and (second is None or num > second):
        second = num
print("Second largest:", second)


# Question 18: Remove duplicate elements from a list without using set().
numbers = [1, 2, 2, 3, 4, 4, 5]
result = []
for num in numbers:
    if num not in result:
        result.append(num)
print(result)


# Question 19: Find common elements between two lists.
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = []
for num in list1:
    if num in list2 and num not in common:
        common.append(num)
print("Common elements:", common)


# Question 20: Move all zeros to the end without changing other element order.
numbers = [0, 1, 0, 3, 12]
result = []
zero_count = 0
for num in numbers:
    if num == 0:
        zero_count += 1
    else:
        result.append(num)
result.extend([0] * zero_count)
print(result)


# Question 21: Find the missing number in a list containing numbers from 1 to N.
numbers = [1, 2, 4, 5, 6]
n = 6
expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)
print("Missing number:", expected_sum - actual_sum)


# Question 22: Maximum difference where the larger element appears after the smaller.
numbers = [7, 1, 5, 3, 6, 4]
minimum = numbers[0]
max_difference = numbers[1] - numbers[0]
for num in numbers[1:]:
    difference = num - minimum
    if difference > max_difference:
        max_difference = difference
    if num < minimum:
        minimum = num
print("Maximum difference:", max_difference)


# Question 23: Rotate a list to the right by K positions.
numbers = [1, 2, 3, 4, 5]
k = 2
k = k % len(numbers)
result = numbers[-k:] + numbers[:-k]
print(result)


# Question 24: Find all pairs in a list whose sum equals a target.
numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9
pairs = []
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            pairs.append((numbers[i], numbers[j]))
print("Pairs:", pairs)


# Question 25: Count the frequency of each word in a paragraph.
paragraph = "python is easy and python is powerful"
frequency = {}
for word in paragraph.lower().split():
    word = word.strip(".,!?;:")
    frequency[word] = frequency.get(word, 0) + 1
print(frequency)


# Question 26: Merge two dictionaries and add values for common keys.
dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"b": 5, "c": 15, "d": 40}
result = dict1.copy()
for key, value in dict2.items():
    result[key] = result.get(key, 0) + value
print(result)


# Question 27: Sort a dictionary based on its values.
marks = {"Amit": 75, "Riya": 90, "Karan": 82}
sorted_marks = dict(sorted(marks.items(), key=lambda item: item[1]))
print(sorted_marks)


# Question 28: Find the student with the highest marks.
students = [
    {"name": "Amit", "marks": 78},
    {"name": "Riya", "marks": 92},
    {"name": "Karan", "marks": 85}
]
top_student = students[0]
for student in students:
    if student["marks"] > top_student["marks"]:
        top_student = student
print("Highest marks:", top_student["name"], top_student["marks"])


# Question 29: Group words based on their first character using a dictionary.
words = ["apple", "ant", "banana", "ball", "cat", "car"]
groups = {}
for word in words:
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)
print(groups)


# Question 30: Convert two lists into a dictionary.
keys = ["name", "age", "city"]
values = ["Amit", 21, "Nashik"]
result = {}
for i in range(len(keys)):
    result[keys[i]] = values[i]
print(result)


# Question 31: Recursive function to calculate factorial.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))


# Question 32: Recursive function to find the sum of digits.
def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)

print("Sum of digits:", sum_digits(1234))


# Question 33: Implement your own map() function.
def my_map(function, items):
    result = []
    for item in items:
        result.append(function(item))
    return result

numbers = [1, 2, 3, 4]
print(my_map(lambda x: x * 2, numbers))


# Question 34: Function that returns only even numbers from a list.
def get_even_numbers(numbers):
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num)
    return result

print(get_even_numbers([1, 2, 3, 4, 5, 6]))


# Question 35: Write a function to flatten a nested list.
def flatten(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

print(flatten([1, [2, 3], [4, [5, 6]]]))


# Question 36: Student Management System.
# Operations: Add, display, search by ID, update and delete students.
students = {}

def add_student(student_id, name, marks):
    students[student_id] = {"name": name, "marks": marks}

def display_students():
    for student_id, details in students.items():
        print(student_id, details)

def search_student(student_id):
    if student_id in students:
        print(student_id, students[student_id])
    else:
        print("Student not found")

def update_student(student_id, name, marks):
    if student_id in students:
        students[student_id] = {"name": name, "marks": marks}
        print("Student updated")
    else:
        print("Student not found")

def delete_student(student_id):
    if student_id in students:
        del students[student_id]
        print("Student deleted")
    else:
        print("Student not found")

add_student(101, "Amit", 85)
add_student(102, "Riya", 92)
display_students()
search_student(101)
update_student(101, "Amit", 88)
delete_student(102)
display_students()


# Question 37: Bank Account Management.
# Operations: Create account, deposit, withdraw, check balance and display details.
class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited")
        else:
            print("Enter a valid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Balance:", self.balance)

    def display_details(self):
        print("Account number:", self.account_number)
        print("Name:", self.name)
        print("Balance:", self.balance)

account = BankAccount(1001, "Amit", 5000)
account.deposit(1000)
account.withdraw(2000)
account.check_balance()
account.display_details()


# Question 38: Employee Salary Management.
# Calculate gross salary, deductions and net salary.
employee = {"id": 1, "name": "Amit", "basic_salary": 30000}
basic = employee["basic_salary"]
hra = basic * 0.20
da = basic * 0.10
gross_salary = basic + hra + da
deductions = basic * 0.05
net_salary = gross_salary - deductions
print("Employee:", employee["name"])
print("Gross salary:", gross_salary)
print("Deductions:", deductions)
print("Net salary:", net_salary)


# Question 39: Library Management System.
# Operations: Add books, display, issue, return and search by title.
books = {}

def add_book(book_id, title):
    books[book_id] = {"title": title, "available": True}

def display_books():
    for book_id, details in books.items():
        status = "Available" if details["available"] else "Issued"
        print(book_id, details["title"], status)

def issue_book(book_id):
    if book_id in books and books[book_id]["available"]:
        books[book_id]["available"] = False
        print("Book issued")
    else:
        print("Book not available")

def return_book(book_id):
    if book_id in books and not books[book_id]["available"]:
        books[book_id]["available"] = True
        print("Book returned")
    else:
        print("Book was not issued or does not exist")

def search_book(title):
    found = False
    for book_id, details in books.items():
        if title.lower() in details["title"].lower():
            print(book_id, details["title"])
            found = True
    if not found:
        print("Book not found")

add_book(1, "Python Basics")
add_book(2, "SQL for Beginners")
display_books()
issue_book(1)
return_book(1)
search_book("Python")
display_books()


# Question 40: Task Management System.
# Visible operations in the image: Add, view, update, delete and mark task completed.
tasks = {}

def add_task(task_id, task_name):
    tasks[task_id] = {"name": task_name, "completed": False}
    print("Task added")

def view_tasks():
    if not tasks:
        print("No tasks found")
    for task_id, details in tasks.items():
        status = "Completed" if details["completed"] else "Pending"
        print(task_id, details["name"], status)

def update_task(task_id, new_name):
    if task_id in tasks:
        tasks[task_id]["name"] = new_name
        print("Task updated")
    else:
        print("Task not found")

def delete_task(task_id):
    if task_id in tasks:
        del tasks[task_id]
        print("Task deleted")
    else:
        print("Task not found")

def mark_completed(task_id):
    if task_id in tasks:
        tasks[task_id]["completed"] = True
        print("Task marked as completed")
    else:
        print("Task not found")

add_task(1, "Complete Python practice")
add_task(2, "Revise SQL")
view_tasks()
update_task(2, "Practise SQL queries")
mark_completed(1)
delete_task(2)
view_tasks()

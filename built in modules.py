# builtin_modules_assessment.py

# Importing Modules
import math
import os
import datetime
import random
import statistics

# Math Module
def math_operations():
    print("# Math Module")
    num = 16
    print(f"Square root of {num}: {math.sqrt(num)}")
    print(f"Absolute value of -10: {math.fabs(-10)}")
    print(f"Factorial of 5: {math.factorial(5)}")
    print()

# OS Module
def os_operations():
    print("# OS Module")
    print(f"Current working directory: {os.getcwd()}")
    print(f"List of files and directories: {os.listdir()}")
    print()

# Datetime Module
def datetime_operations():
    print("# Datetime Module")
    current_date = datetime.date.today()
    print(f"Current date: {current_date}")
    current_time = datetime.datetime.now()
    print(f"Current date and time: {current_time}")
    print()

# Random Module
def random_operations():
    print("# Random Module")
    numbers = [1, 2, 3, 4, 5]
    print(f"Random choice from {numbers}: {random.choice(numbers)}")
    random.shuffle(numbers)
    print(f"Shuffled list: {numbers}")
    print()

# Statistics Module
def statistics_operations():
    print("# Statistics Module")
    data = [1, 2, 3, 4, 5]
    print(f"Mean of {data}: {statistics.mean(data)}")
    print(f"Median of {data}: {statistics.median(data)}")
    print(f"Standard deviation of {data}: {statistics.stdev(data)}")
    print()




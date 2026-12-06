"""
questions.py
Verified question bank for FBISE Python PBA Practice & Weakness Finder.

All questions are ORIGINAL PRACTICE QUESTIONS based on the official
FBISE Composite PBA Assessment Framework (Inclusive Scheme of Studies 2024)
for HSSC Computer Science – Annual Examination 2027 & onwards.

They are NOT official examination questions.
Each question references the relevant official SLO(s).
"""

QUESTIONS = [
    # ============================================================
    # TOPIC 01: Variables, Operators & Input/Output
    # ============================================================
    {
        "id": "Q001",
        "topic_id": "TOPIC_01",
        "topic": "Variables, Operators & Input/Output",
        "question_type": "write_code",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-02",
        "prompt": "Write a Python program that asks the user to enter two numbers and then prints their sum, difference, product and quotient.",
        "code": None,
        "options": [],
        "answer": """num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)""",
        "hint": "Use input() and convert to float. Use +, -, *, / operators.",
        "explanation": "input() always returns a string, so we convert it to float for arithmetic. The four basic arithmetic operators are used.",
        "common_mistake": "Forgetting to convert input to int/float, which causes TypeError on arithmetic.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "List of Practicals – Write and execute simple programs that uses variables and operators with input/output handling in Python",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q002",
        "topic_id": "TOPIC_01",
        "topic": "Variables, Operators & Input/Output",
        "question_type": "predict_output",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-02",
        "prompt": "What will be the output of the following code?",
        "code": """a = 15
b = 4
print(a // b)
print(a % b)
print(a ** 2)""",
        "options": [],
        "answer": "3\n3\n225",
        "hint": "// is floor division, % is modulus, ** is exponentiation.",
        "explanation": "15 // 4 = 3 (floor division), 15 % 4 = 3 (remainder), 15 ** 2 = 225.",
        "common_mistake": "Confusing // with / (true division) or % with division.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "List of Practicals – variables and operators",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q003",
        "topic_id": "TOPIC_01",
        "topic": "Variables, Operators & Input/Output",
        "question_type": "find_error",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-02 / CS-11-C-07",
        "prompt": "Examine the following Python program, identify any errors, and correct them.",
        "code": """name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello", name, "you will be", age + 5, "in five years")""",
        "options": [],
        "answer": """name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hello", name, "you will be", age + 5, "in five years")""",
        "hint": "Look at the type of the age variable.",
        "explanation": "input() returns a string. Adding a string and an integer causes TypeError. Convert age to int.",
        "common_mistake": "Not converting input to the correct data type before arithmetic.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Debugging ways (SLO CS-11-C-07)",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 02: Sequence, Selection & Repetition
    # ============================================================
    {
        "id": "Q004",
        "topic_id": "TOPIC_02",
        "topic": "Sequence, Selection & Repetition",
        "question_type": "write_code",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-05",
        "prompt": "Write a Python program that asks the user to enter a number and prints whether it is even or odd.",
        "code": None,
        "options": [],
        "answer": """num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")""",
        "hint": "Use the modulus operator % and an if-else statement.",
        "explanation": "Any even number leaves remainder 0 when divided by 2. The if-else structure implements selection.",
        "common_mistake": "Using = instead of == for comparison, or forgetting indentation.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "sequence, selection, and repetition",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q005",
        "topic_id": "TOPIC_02",
        "topic": "Sequence, Selection & Repetition",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-05",
        "prompt": "Write a Python program that prints the multiplication table of a number entered by the user (from 1 to 10).",
        "code": None,
        "options": [],
        "answer": """num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)""",
        "hint": "Use a for loop with range(1, 11).",
        "explanation": "range(1, 11) generates numbers 1 through 10. The loop body prints one line of the table each time.",
        "common_mistake": "Using range(10) which starts from 0, or incorrect string formatting.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "sequence, selection, and repetition – print the table of a number",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q006",
        "topic_id": "TOPIC_02",
        "topic": "Sequence, Selection & Repetition",
        "question_type": "predict_output",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-05",
        "prompt": "What will be the output of the following code?",
        "code": """count = 0
for i in range(1, 6):
    if i % 2 == 0:
        count = count + 1
print(count)""",
        "options": [],
        "answer": "2",
        "hint": "Count how many even numbers are there between 1 and 5.",
        "explanation": "Even numbers in range(1,6) are 2 and 4. So count becomes 2.",
        "common_mistake": "Including 0 or miscounting the range.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "sequence, selection, and repetition",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q007",
        "topic_id": "TOPIC_02",
        "topic": "Sequence, Selection & Repetition",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-05",
        "prompt": "Write a Python program that keeps asking the user to enter positive numbers and stops when a negative number is entered. Then print the sum of all positive numbers entered.",
        "code": None,
        "options": [],
        "answer": """total = 0
while True:
    num = int(input("Enter a number (negative to stop): "))
    if num < 0:
        break
    total = total + num
print("Sum of positive numbers:", total)""",
        "hint": "Use a while True loop and break when a negative number is entered.",
        "explanation": "An infinite loop with break is a common pattern for ‘keep going until a sentinel value’.",
        "common_mistake": "Forgetting to update the total or placing the break incorrectly.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Question style – continue until negative number",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 03: Functions
    # ============================================================
    {
        "id": "Q008",
        "topic_id": "TOPIC_03",
        "topic": "Functions",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-06",
        "prompt": "Write a Python function that takes a number as parameter, squares it, and returns the result. Then write a program that keeps calling this function until the user enters a negative number.",
        "code": None,
        "options": [],
        "answer": """def square(n):
    return n * n

while True:
    num = int(input("Enter a number (negative to stop): "))
    if num < 0:
        break
    print("Square:", square(num))""",
        "hint": "Define a function with def and use return. Call it inside a loop.",
        "explanation": "This matches the official model question style: function + loop until negative.",
        "common_mistake": "Using print inside the function instead of return, or forgetting to call the function.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.1 – function that squares and continues until negative",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q009",
        "topic_id": "TOPIC_03",
        "topic": "Functions",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-06",
        "prompt": "Write a Python function named is_even that takes one parameter and returns True if the number is even, otherwise False. Test the function with a few numbers.",
        "code": None,
        "options": [],
        "answer": """def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

print(is_even(4))
print(is_even(7))
print(is_even(0))""",
        "hint": "Use the modulus operator and return True/False.",
        "explanation": "Functions that return boolean values are useful for decision making later.",
        "common_mistake": "Printing instead of returning, or using = instead of ==.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "decompose a problem into sub-problems and implement those sub-problems using functions",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q010",
        "topic_id": "TOPIC_03",
        "topic": "Functions",
        "question_type": "predict_output",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-06",
        "prompt": "What will be the output of the following code?",
        "code": """def greet(name):
    return "Hello " + name

print(greet("Ali"))
print(greet("Sara"))""",
        "options": [],
        "answer": "Hello Ali\nHello Sara",
        "hint": "The function returns a string which is then printed.",
        "explanation": "Each call to greet returns a new string that is immediately printed.",
        "common_mistake": "Thinking the function prints by itself.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "functions",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 04: Lists
    # ============================================================
    {
        "id": "Q011",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "write_code",
        "difficulty": "easy",
        "learning_objective": "SLO CS-12-C-02 / CS-12-C-03",
        "prompt": "You are a weather scientist tracking the rainfall (in mm) for each month. Store the following data in a Python list and print it:\n[50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]",
        "code": None,
        "options": [],
        "answer": """rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
print(rainfall)""",
        "hint": "Just create a list with the given values and print it.",
        "explanation": "This matches the official model question style for lists.",
        "common_mistake": "Using parentheses instead of square brackets.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.3 – rainfall list",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q012",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "predict_output",
        "difficulty": "easy",
        "learning_objective": "SLO CS-12-C-02",
        "prompt": "What does the following Python code print?",
        "code": """rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
print(max(rainfall))
print(min(rainfall))""",
        "options": [],
        "answer": "120\n30",
        "hint": "max() returns the largest value, min() the smallest.",
        "explanation": "Directly from the official model paper style.",
        "common_mistake": "Misreading the largest/smallest number in the list.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.3(b)",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q013",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "find_error",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-02 / CS-11-C-07",
        "prompt": "Examine the following Python program, identify any errors, and correct them.",
        "code": """rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
avg = sum(rainfall) / 12
print("average rainfall = ", average)""",
        "options": [],
        "answer": """rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
avg = sum(rainfall) / 12
print("average rainfall = ", avg)""",
        "hint": "Look carefully at the variable name in the print statement.",
        "explanation": "The variable is named avg but the print statement uses average (NameError). Official model paper style.",
        "common_mistake": "Inconsistent variable names.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.3(c) – find and correct errors",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q014",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-03",
        "prompt": "Using the rainfall list [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65], write a program that counts and prints how many months had rainfall greater than or equal to 70 mm.",
        "code": None,
        "options": [],
        "answer": """rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
count = 0
for value in rainfall:
    if value >= 70:
        count = count + 1
print("Months with rainfall >= 70 mm:", count)""",
        "hint": "Use a for loop and a counter variable.",
        "explanation": "This is a classic list traversal + condition pattern required by the curriculum.",
        "common_mistake": "Off-by-one errors in range() or incorrect comparison operator.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "lists and complex algorithms",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q015",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-03",
        "prompt": "Write a Python program that creates a list of 5 numbers entered by the user and then prints the largest number in the list without using the max() function.",
        "code": None,
        "options": [],
        "answer": """numbers = []
for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
print("Largest number:", largest)""",
        "hint": "Start by assuming the first element is the largest, then compare with the rest.",
        "explanation": "Manually finding the maximum teaches the underlying algorithm.",
        "common_mistake": "Starting largest with 0 (fails for negative numbers) or incorrect indentation.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "implement complex algorithms that use lists",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 05: File Handling
    # ============================================================
    {
        "id": "Q016",
        "topic_id": "TOPIC_05",
        "topic": "File Handling",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-02",
        "prompt": "Write a Python program that opens an existing text file named 'data.txt', reads its contents, and prints each line one by one.",
        "code": None,
        "options": [],
        "answer": """file = open("data.txt", "r")
for line in file:
    print(line.strip())
file.close()""",
        "hint": "Use open() in read mode and a for loop over the file object.",
        "explanation": "This matches the official model question Q.No.2 exactly in style.",
        "common_mistake": "Forgetting to close the file or not handling the newline characters.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.2 – open existing file and print each line",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q017",
        "topic_id": "TOPIC_05",
        "topic": "File Handling",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-02",
        "prompt": "Write a Python program that creates a new file named 'students.txt' and writes the names of three students (one name per line) into it.",
        "code": None,
        "options": [],
        "answer": """file = open("students.txt", "w")
file.write("Ali\\n")
file.write("Sara\\n")
file.write("Ahmed\\n")
file.close()""",
        "hint": "Open the file in write mode ('w') and use write().",
        "explanation": "Write mode creates the file if it does not exist. Remember to add newline characters.",
        "common_mistake": "Forgetting '\\n' so all names appear on one line.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "file handling (disk IO to write to storage)",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q018",
        "topic_id": "TOPIC_05",
        "topic": "File Handling",
        "question_type": "find_error",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-02 / CS-11-C-07",
        "prompt": "Examine the following code, identify the error(s), and correct them.",
        "code": """file = open("data.txt", "r")
content = file.read
print(content)
file.close()""",
        "options": [],
        "answer": """file = open("data.txt", "r")
content = file.read()
print(content)
file.close()""",
        "hint": "Look at how the read method is called.",
        "explanation": "file.read is a method reference; it must be called with parentheses: file.read().",
        "common_mistake": "Forgetting parentheses when calling methods.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "debugging + file handling",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 06: Debugging
    # ============================================================
    {
        "id": "Q019",
        "topic_id": "TOPIC_06",
        "topic": "Debugging",
        "question_type": "find_error",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-07 / CS-12-C-04",
        "prompt": "Find and correct the error(s) in the following code.",
        "code": """for i in range(5)
    print(i)""",
        "options": [],
        "answer": """for i in range(5):
    print(i)""",
        "hint": "Look at the end of the for statement.",
        "explanation": "A colon (:) is required at the end of for, if, while, def statements.",
        "common_mistake": "Missing colon – a very common beginner syntax error.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "ways of debugging / advanced debugging techniques",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q020",
        "topic_id": "TOPIC_06",
        "topic": "Debugging",
        "question_type": "find_error",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-07",
        "prompt": "Find and correct the error(s) in the following code.",
        "code": """numbers = [10, 20, 30, 40]
print(numbers[4])""",
        "options": [],
        "answer": """numbers = [10, 20, 30, 40]
print(numbers[3])   # or any valid index 0-3""",
        "hint": "Python list indices start at 0.",
        "explanation": "The list has indices 0,1,2,3. Index 4 is out of range (IndexError).",
        "common_mistake": "Off-by-one error with list indices.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "debugging",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 07: Turtle Graphics & Libraries
    # ============================================================
    {
        "id": "Q021",
        "topic_id": "TOPIC_07",
        "topic": "Turtle Graphics & Libraries",
        "question_type": "write_code",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-03 / CS-11-C-04",
        "prompt": "Write a Python program using the Turtle library that draws a square of side 100 pixels.",
        "code": None,
        "options": [],
        "answer": """import turtle
t = turtle.Turtle()
for i in range(4):
    t.forward(100)
    t.right(90)
turtle.done()""",
        "hint": "Import turtle, create a Turtle object, use forward and right in a loop.",
        "explanation": "A square has 4 equal sides and 90-degree turns. This is a standard Turtle practical.",
        "common_mistake": "Forgetting import turtle or turtle.done().",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Draw different shapes using Turtle library functions",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q022",
        "topic_id": "TOPIC_07",
        "topic": "Turtle Graphics & Libraries",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-03",
        "prompt": "Write a Python Turtle program that draws an equilateral triangle with side length 150.",
        "code": None,
        "options": [],
        "answer": """import turtle
t = turtle.Turtle()
for i in range(3):
    t.forward(150)
    t.left(120)
turtle.done()""",
        "hint": "An equilateral triangle needs 3 sides and external angle of 120 degrees.",
        "explanation": "Turning left (or right) by 120 degrees three times produces an equilateral triangle.",
        "common_mistake": "Using 60 degrees instead of 120 for the turn.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Turtle Graphics",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 08: Searching & Sorting
    # ============================================================
    {
        "id": "Q023",
        "topic_id": "TOPIC_08",
        "topic": "Searching & Sorting",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-B-02",
        "prompt": "Write a Python function that performs Linear Search. It should take a list and a target value, and return the index if found, otherwise return -1.",
        "code": None,
        "options": [],
        "answer": """def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return i
    return -1

numbers = [10, 25, 30, 45, 50]
print(linear_search(numbers, 30))
print(linear_search(numbers, 100))""",
        "hint": "Traverse the list one by one and compare.",
        "explanation": "Linear search checks every element until the target is found or the list ends.",
        "common_mistake": "Returning the value instead of the index, or incorrect return when not found.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Apply common search algorithms – linear search",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q024",
        "topic_id": "TOPIC_08",
        "topic": "Searching & Sorting",
        "question_type": "predict_output",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-B-02",
        "prompt": "The following sorted list is given:\n[10, 36, 47, 52, 65, 71, 83, 87, 93]\nUsing Binary Search, how many comparisons are needed to find the number 36? Show the steps briefly.",
        "code": None,
        "options": [],
        "answer": "Steps:\n1. mid = 52 → 36 < 52 → search left half\n2. mid = 36 → found\nNumber of comparisons: 2",
        "hint": "Binary search repeatedly halves the search space.",
        "explanation": "Official model paper asks for binary search with trace. This trains the same skill.",
        "common_mistake": "Treating the list as unsorted or counting wrong mid points.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.6 – binary search with trace table",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q025",
        "topic_id": "TOPIC_08",
        "topic": "Searching & Sorting",
        "question_type": "write_code",
        "difficulty": "challenging",
        "learning_objective": "SLO CS-11-B-02",
        "prompt": "Write a Python program that sorts a list of numbers in ascending order using Bubble Sort and prints the sorted list.",
        "code": None,
        "options": [],
        "answer": """def bubble_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
    return lst

numbers = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(numbers))""",
        "hint": "Compare adjacent elements and swap if they are in wrong order. Repeat.",
        "explanation": "Bubble Sort is one of the algorithms required by the official practical list.",
        "common_mistake": "Incorrect loop bounds leading to index errors.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Sort using Bubble sort / insertion sort",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 09: Flowcharts & Pseudocode
    # ============================================================
    {
        "id": "Q026",
        "topic_id": "TOPIC_09",
        "topic": "Flowcharts & Pseudocode",
        "question_type": "write_code",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-B-01",
        "prompt": "Write pseudocode to input three numbers and print the smallest number.",
        "code": None,
        "options": [],
        "answer": """START
INPUT num1, num2, num3
IF num1 <= num2 AND num1 <= num3 THEN
    PRINT num1
ELSE IF num2 <= num1 AND num2 <= num3 THEN
    PRINT num2
ELSE
    PRINT num3
ENDIF
END""",
        "hint": "Compare each number with the other two.",
        "explanation": "This matches the style of official practicals on computational problem solving.",
        "common_mistake": "Using incorrect logical operators or missing cases.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Create flowchart/pseudocode – print the largest/smallest number",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q027",
        "topic_id": "TOPIC_09",
        "topic": "Flowcharts & Pseudocode",
        "question_type": "write_code",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-B-01",
        "prompt": "Write pseudocode that prints all even numbers from 1 to 100.",
        "code": None,
        "options": [],
        "answer": """START
FOR i FROM 1 TO 100 DO
    IF i MOD 2 = 0 THEN
        PRINT i
    ENDIF
END FOR
END""",
        "hint": "Use a loop and check if the number is divisible by 2.",
        "explanation": "Classic repetition + selection problem from the official list.",
        "common_mistake": "Starting from 0 or using wrong modulus operator notation.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Print even/odd numbers",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 10: Boolean Logic & Karnaugh Maps
    # ============================================================
    {
        "id": "Q028",
        "topic_id": "TOPIC_10",
        "topic": "Boolean Logic & Karnaugh Maps",
        "question_type": "short_answer",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-A-01",
        "prompt": "Create the truth table for the Boolean expression: F = A AND (B OR C)",
        "code": None,
        "options": [],
        "answer": """A B C | B OR C | F = A AND (B OR C)
0 0 0 |   0    | 0
0 0 1 |   1    | 0
0 1 0 |   1    | 0
0 1 1 |   1    | 0
1 0 0 |   0    | 0
1 0 1 |   1    | 1
1 1 0 |   1    | 1
1 1 1 |   1    | 1""",
        "hint": "First compute B OR C, then AND the result with A.",
        "explanation": "Truth tables are a required practical skill under Domain A.",
        "common_mistake": "Incorrect order of operations or missing rows.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Create truth tables for expressions up to 3 inputs",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q029",
        "topic_id": "TOPIC_10",
        "topic": "Boolean Logic & Karnaugh Maps",
        "question_type": "short_answer",
        "difficulty": "challenging",
        "learning_objective": "SLO CS-11-A-01",
        "prompt": "Simplify the Boolean function using a Karnaugh map (3 variables):\nF = A'B'C' + A'BC' + AB'C' + AB'C + ABC' + ABC + A'BC\nAlso write the simplified expression.",
        "code": None,
        "options": [],
        "answer": "Simplified expression: F = A + C' + B\n(Exact grouping may vary slightly; the minimal form is usually A + B + C' or equivalent depending on the exact minterms.)",
        "hint": "Group adjacent 1s in powers of 2 (1,2,4,8).",
        "explanation": "This is directly based on the style of the official model question on Karnaugh maps.",
        "common_mistake": "Incorrect grouping or missing essential prime implicants.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.5 – Simplify using Karnaugh Map",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 11: Data Visualization
    # ============================================================
    {
        "id": "Q030",
        "topic_id": "TOPIC_11",
        "topic": "Data Visualization",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-D-03",
        "prompt": "Write a Python program that generates a simple dataset where y = 3x + 4 for x values from 1 to 10, and plots a line chart. (You may use matplotlib)",
        "code": None,
        "options": [],
        "answer": """import matplotlib.pyplot as plt
x = list(range(1, 11))
y = [3 * i + 4 for i in x]
plt.plot(x, y)
plt.title("y = 3x + 4")
plt.xlabel("x")
plt.ylabel("y")
plt.show()""",
        "hint": "Create lists for x and y, then use plt.plot().",
        "explanation": "Matches the official model question style for generating dataset and plotting line chart.",
        "common_mistake": "Forgetting to import matplotlib or not calling show().",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.7 – generate dataset y=3x+4 and plot line chart and box plot",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q031",
        "topic_id": "TOPIC_11",
        "topic": "Data Visualization",
        "question_type": "short_answer",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-D-03",
        "prompt": "Name four different types of charts/graphs that can be used to visualize data according to the FBISE practical list.",
        "code": None,
        "options": [],
        "answer": "Scatter plot, Bar chart, Pie chart, Boxplot (or Line graph)",
        "hint": "Look at the official list of practicals under Domain D.",
        "explanation": "The official document explicitly lists: scatter plot / bar chart / pie chart / boxplot / line graph.",
        "common_mistake": "Naming charts not mentioned in the curriculum.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Create a scatter plot/ bar chart/ pie chart/ boxplot/ line graph",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # TOPIC 12: Prototype / MVP & Data Collection
    # ============================================================
    {
        "id": "Q032",
        "topic_id": "TOPIC_12",
        "topic": "Prototype / MVP & Entrepreneurship",
        "question_type": "short_answer",
        "difficulty": "medium",
        "learning_objective": "SLO EN-11-H-01 / EN-12-H-01",
        "prompt": "You want to create an MVP (Minimum Viable Product) for an online bookstore. Answer the following:\n(a) What is the most essential feature for the first version?\n(b) Suggest one tool/technology for Frontend and one for Backend.\n(c) List three possible future improvements after gathering user feedback.",
        "code": None,
        "options": [],
        "answer": "(a) Ability to browse books and place an order / view book details and prices.\n(b) Frontend: HTML/CSS/JavaScript or Streamlit/React; Backend: Python (Flask/Django) or Node.js.\n(c) User reviews, payment gateway, recommendation system, wishlist, search filters.",
        "hint": "MVP means the smallest version that still delivers value and can be tested.",
        "explanation": "Directly based on the official model questions about prototype and MVP.",
        "common_mistake": "Suggesting too many features for an MVP.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Create and test a basic prototype / minimum viable product",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q033",
        "topic_id": "TOPIC_12",
        "topic": "Prototype / MVP & Entrepreneurship",
        "question_type": "short_answer",
        "difficulty": "medium",
        "learning_objective": "SLO EN-11-H-01",
        "prompt": "Look at a typical online bookstore prototype (with sections for Top Selling, Categories, Charts, etc.). Answer:\n(a) What do you think is the strongest part of the design?\n(b) What changes would you recommend to make it more user-friendly?\n(c) Are the labels easy to read? Justify.",
        "code": None,
        "options": [],
        "answer": "(a) Clear visual hierarchy and use of charts for data (strongest part varies).\n(b) Larger fonts, better contrast, simpler navigation, mobile responsiveness, clearer call-to-action buttons.\n(c) Depends on the actual design; generally labels should be short, high-contrast, and consistent.",
        "hint": "Focus on usability, clarity, and essential features.",
        "explanation": "Matches the exact style of official model questions on prototype feedback.",
        "common_mistake": "Giving vague answers without justification.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.4 – prototype feedback questions",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q034",
        "topic_id": "TOPIC_12",
        "topic": "Data Collection Strategies",
        "question_type": "short_answer",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-G-01",
        "prompt": "You are assigned to explore the reasons behind students' preferences for online learning compared to in-person learning. Write any four interview questions you would ask to gather qualitative data.",
        "code": None,
        "options": [],
        "answer": "Example answers:\n1. What do you like most about online learning?\n2. What challenges do you face in online classes?\n3. How does your motivation differ between online and in-person classes?\n4. Which mode helps you understand difficult topics better and why?",
        "hint": "Questions should be open-ended to gather qualitative insights.",
        "explanation": "Official model paper asks exactly this type of question.",
        "common_mistake": "Asking only yes/no questions instead of open-ended ones.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Model Q.No.8 – interview questions for qualitative data",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q035",
        "topic_id": "TOPIC_12",
        "topic": "Data Collection Strategies",
        "question_type": "short_answer",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-G-01",
        "prompt": "Design a short questionnaire (at least four closed-ended questions) to understand students' reading habits. The survey will be given to 50 students.",
        "code": None,
        "options": [],
        "answer": "Example:\n1. How many books do you read per month? (0 / 1-2 / 3-5 / more than 5)\n2. What type of books do you prefer? (Fiction / Non-fiction / Academic / Comics)\n3. Do you prefer reading physical books or e-books? (Physical / E-books / Both)\n4. How much time do you spend reading daily? (Less than 30 min / 30-60 min / More than 1 hour)",
        "hint": "Closed-ended questions have fixed options.",
        "explanation": "Matches the official requirement for designing data-collection instruments.",
        "common_mistake": "Writing open-ended questions when closed-ended are required.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Design a strategy for collecting data – surveys",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },

    # ============================================================
    # Additional practice questions for depth
    # ============================================================
    {
        "id": "Q036",
        "topic_id": "TOPIC_02",
        "topic": "Sequence, Selection & Repetition",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-05",
        "prompt": "Write a Python program that calculates the factorial of a positive integer entered by the user using a loop.",
        "code": None,
        "options": [],
        "answer": """n = int(input("Enter a positive integer: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print("Factorial:", fact)""",
        "hint": "Initialize result to 1 and multiply in a loop.",
        "explanation": "Factorial is explicitly listed in the official practicals (find the factorial of a number).",
        "common_mistake": "Starting the loop from 0 or initializing fact to 0.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Find the factorial of a number",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q037",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-03",
        "prompt": "Write a Python program that takes a list of numbers and creates two new lists: one containing even numbers and one containing odd numbers from the original list.",
        "code": None,
        "options": [],
        "answer": """numbers = [12, 7, 9, 20, 15, 8, 3, 16]
evens = []
odds = []
for n in numbers:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)
print("Even numbers:", evens)
print("Odd numbers:", odds)""",
        "hint": "Use two empty lists and append inside a loop.",
        "explanation": "List filtering is a core skill under advanced list algorithms.",
        "common_mistake": "Modifying the original list instead of creating new ones.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "implement complex algorithms that use lists",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q038",
        "topic_id": "TOPIC_03",
        "topic": "Functions",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-06",
        "prompt": "Write a function that takes a list of numbers and returns the average. Call the function with the rainfall list and print the result.",
        "code": None,
        "options": [],
        "answer": """def average(lst):
    return sum(lst) / len(lst)

rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
print("Average rainfall:", average(rainfall))""",
        "hint": "Use sum() and len() inside the function.",
        "explanation": "Decomposing the average calculation into a reusable function.",
        "common_mistake": "Division by zero if list is empty (not required at this level).",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "functions that perform mathematical operations",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q039",
        "topic_id": "TOPIC_01",
        "topic": "Variables, Operators & Input/Output",
        "question_type": "predict_output",
        "difficulty": "easy",
        "learning_objective": "SLO CS-11-C-02",
        "prompt": "What is the output of the following code?",
        "code": """x = 10
y = 3
print(x / y)
print(x // y)
print(type(x / y))""",
        "options": [],
        "answer": "3.333...\n3\n<class 'float'>",
        "hint": "/ performs true division, // performs floor division.",
        "explanation": "True division always returns float in Python 3.",
        "common_mistake": "Expecting integer division from /.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "operators",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q040",
        "topic_id": "TOPIC_02",
        "topic": "Sequence, Selection & Repetition",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-05",
        "prompt": "Write a Python program that prints all numbers from 1 to 50 that are divisible by both 3 and 5.",
        "code": None,
        "options": [],
        "answer": """for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print(i)""",
        "hint": "Use a for loop and a compound condition with 'and'.",
        "explanation": "Combines repetition and selection with logical operators.",
        "common_mistake": "Using 'or' instead of 'and', or wrong range.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "sequence, selection, and repetition",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q041",
        "topic_id": "TOPIC_05",
        "topic": "File Handling",
        "question_type": "write_code",
        "difficulty": "medium",
        "learning_objective": "SLO CS-12-C-02",
        "prompt": "Write a program that reads a text file 'marks.txt' (each line contains one mark) and calculates the average of the marks.",
        "code": None,
        "options": [],
        "answer": """file = open("marks.txt", "r")
total = 0
count = 0
for line in file:
    mark = float(line.strip())
    total = total + mark
    count = count + 1
file.close()
if count > 0:
    print("Average:", total / count)
else:
    print("No marks found")""",
        "hint": "Read line by line, convert to float, keep a running total and count.",
        "explanation": "Combines file handling with basic statistics – realistic practical task.",
        "common_mistake": "Not stripping whitespace or not converting to number.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "file handling + data processing",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q042",
        "topic_id": "TOPIC_08",
        "topic": "Searching & Sorting",
        "question_type": "short_answer",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-B-02",
        "prompt": "Explain the main difference between Linear Search and Binary Search. Which one requires the list to be sorted?",
        "code": None,
        "options": [],
        "answer": "Linear Search checks every element one by one and works on both sorted and unsorted lists.\nBinary Search repeatedly divides the search space in half and requires the list to be sorted.\nBinary Search is generally faster for large sorted lists.",
        "hint": "Think about the prerequisite and the number of comparisons.",
        "explanation": "Conceptual understanding required by the curriculum.",
        "common_mistake": "Saying Binary Search works on unsorted lists.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "Apply common search algorithms",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q043",
        "topic_id": "TOPIC_04",
        "topic": "Lists",
        "question_type": "predict_output",
        "difficulty": "easy",
        "learning_objective": "SLO CS-12-C-02",
        "prompt": "What is the output of the following code?",
        "code": """data = [5, 10, 15, 20, 25]
print(data[1:4])
print(data[-1])
print(len(data))""",
        "options": [],
        "answer": "[10, 15, 20]\n25\n5",
        "hint": "Slicing [start:end] goes up to but not including end. Negative index counts from the end.",
        "explanation": "Basic list operations every student must master.",
        "common_mistake": "Including the end index in the slice.",
        "assessment_mode": "objective",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "data structures (lists)",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q044",
        "topic_id": "TOPIC_06",
        "topic": "Debugging",
        "question_type": "find_error",
        "difficulty": "medium",
        "learning_objective": "SLO CS-11-C-07",
        "prompt": "Find and correct the logical error in the following code that is supposed to count how many numbers are greater than 50.",
        "code": """numbers = [30, 60, 45, 80, 20, 90]
count = 0
for n in numbers:
    if n > 50:
        count = 1
print(count)""",
        "options": [],
        "answer": """numbers = [30, 60, 45, 80, 20, 90]
count = 0
for n in numbers:
    if n > 50:
        count = count + 1
print(count)""",
        "hint": "Look at how the counter is updated.",
        "explanation": "The code sets count to 1 instead of incrementing it. This is a classic logical error.",
        "common_mistake": "Using = instead of += or count = count + 1.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "debugging techniques",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
    {
        "id": "Q045",
        "topic_id": "TOPIC_03",
        "topic": "Functions",
        "question_type": "write_code",
        "difficulty": "challenging",
        "learning_objective": "SLO CS-11-C-06",
        "prompt": "Write a function that takes a number and returns True if it is a prime number, otherwise False. Test it with numbers 7, 10 and 2.",
        "code": None,
        "options": [],
        "answer": """def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(7))
print(is_prime(10))
print(is_prime(2))""",
        "hint": "Check divisibility from 2 up to square root of n.",
        "explanation": "A slightly more advanced function that still stays within Class XII expectations.",
        "common_mistake": "Incorrect range or handling of 1 and 2.",
        "assessment_mode": "self_assessed",
        "source": {
            "document": "Final Computer Science PBA HSSC2024-27.pdf",
            "reference": "functions + problem decomposition",
            "url": "https://www.fbise.edu.pk"
        },
        "provenance": "original_practice_based_on_official_source"
    },
]

# Helper dictionaries for the app
TOPICS = {
    "TOPIC_01": "Variables, Operators & Input/Output",
    "TOPIC_02": "Sequence, Selection & Repetition",
    "TOPIC_03": "Functions",
    "TOPIC_04": "Lists",
    "TOPIC_05": "File Handling",
    "TOPIC_06": "Debugging",
    "TOPIC_07": "Turtle Graphics & Libraries",
    "TOPIC_08": "Searching & Sorting",
    "TOPIC_09": "Flowcharts & Pseudocode",
    "TOPIC_10": "Boolean Logic & Karnaugh Maps",
    "TOPIC_11": "Data Visualization",
    "TOPIC_12": "Prototype / MVP & Data Collection",
}

DIFFICULTIES = ["easy", "medium", "challenging"]

def get_questions_by_topic(topic_id=None):
    if topic_id is None or topic_id == "ALL":
        return QUESTIONS
    return [q for q in QUESTIONS if q["topic_id"] == topic_id]

def get_questions_by_difficulty(difficulty=None):
    if difficulty is None or difficulty == "ALL":
        return QUESTIONS
    return [q for q in QUESTIONS if q["difficulty"] == difficulty]

def get_question_by_id(qid):
    for q in QUESTIONS:
        if q["id"] == qid:
            return q
    return None

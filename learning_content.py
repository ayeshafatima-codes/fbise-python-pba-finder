"""
learning_content.py
Short, beginner-friendly explanations and examples
aligned with official FBISE PBA practicals (Inclusive Scheme 2024).
"""

LEARNING_UNITS = {
    "TOPIC_01": {
        "title": "Variables, Operators & Input/Output",
        "objective": "SLO CS-11-C-02 – Write and execute simple programs that use variables and operators with input/output handling in Python.",
        "prerequisites": "Basic understanding of what a computer program is.",
        "explanation": """
A variable is a name that stores a value. In Python you create a variable simply by writing:

name = "Ali"
age = 17

input() always gives you a string. If you need a number you must convert it:

num = int(input("Enter a number: "))

Common operators:
+  addition
-  subtraction
*  multiplication
/  true division (result is float)
// floor division (result is integer)
%  remainder (modulus)
** exponentiation
""",
        "example": """# Simple calculator
a = float(input("First number: "))
b = float(input("Second number: "))
print("Sum =", a + b)
print("Product =", a * b)""",
        "common_mistakes": [
            "Forgetting to convert input() to int or float",
            "Using = instead of == for comparison",
            "Mixing strings and numbers in arithmetic"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – List of Practicals (variables and operators)"
    },
    "TOPIC_02": {
        "title": "Sequence, Selection & Repetition",
        "objective": "SLO CS-11-C-05 – Translate simple algorithms that use sequence and repetition in Python.",
        "prerequisites": "Variables and basic operators.",
        "explanation": """
Sequence means the computer executes statements one after another from top to bottom.

Selection means choosing different paths using if / elif / else.

Repetition means repeating a block of code using for or while loops.

Example of selection:
if mark >= 40:
    print("Pass")
else:
    print("Fail")

Example of repetition:
for i in range(1, 6):
    print(i)
""",
        "example": """# Print multiplication table
n = int(input("Enter number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)""",
        "common_mistakes": [
            "Missing colon (:) after if/for/while",
            "Incorrect indentation",
            "Using range(10) when you wanted 1 to 10"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – sequence, selection, and repetition"
    },
    "TOPIC_03": {
        "title": "Functions",
        "objective": "SLO CS-11-C-06 – Decompose a problem into sub-problems and implement them using functions.",
        "prerequisites": "Variables, selection and loops.",
        "explanation": """
A function is a reusable block of code that performs a specific task.

def square(n):
    return n * n

result = square(5)   # result becomes 25

Functions help you break a large problem into smaller, manageable pieces.
""",
        "example": """def is_even(num):
    return num % 2 == 0

print(is_even(4))   # True
print(is_even(7))   # False""",
        "common_mistakes": [
            "Using print inside the function instead of return",
            "Forgetting the parentheses when calling the function",
            "Not defining the function before calling it"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – functions that solve a large problem by decomposing"
    },
    "TOPIC_04": {
        "title": "Lists",
        "objective": "SLO CS-12-C-02 / CS-12-C-03 – Use data structures (lists) and implement algorithms that use lists.",
        "prerequisites": "Loops and basic variables.",
        "explanation": """
A list stores multiple values in order:

rainfall = [50, 80, 60, 30, 120]

Useful operations:
len(rainfall)      # number of items
max(rainfall)      # largest value
min(rainfall)      # smallest value
sum(rainfall)      # total
rainfall.append(70) # add an item
""",
        "example": """rainfall = [50, 80, 60, 30, 120, 90, 70, 100, 85, 95, 40, 65]
print("Maximum:", max(rainfall))
print("Minimum:", min(rainfall))
print("Average:", sum(rainfall) / len(rainfall))""",
        "common_mistakes": [
            "Using index that does not exist (IndexError)",
            "Forgetting that indices start at 0",
            "Modifying a list while looping over it carelessly"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – lists and Model Q.No.3"
    },
    "TOPIC_05": {
        "title": "File Handling",
        "objective": "SLO CS-12-C-02 – File handling (disk IO to write to storage).",
        "prerequisites": "Basic Python syntax.",
        "explanation": """
To read a file:
file = open("data.txt", "r")
for line in file:
    print(line.strip())
file.close()

To write a file:
file = open("output.txt", "w")
file.write("Hello\\n")
file.close()
""",
        "example": """# Read and print every line
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())""",
        "common_mistakes": [
            "Forgetting to close the file",
            "Using wrong mode ('r' vs 'w')",
            "Not handling the newline character"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – Model Q.No.2"
    },
    "TOPIC_06": {
        "title": "Debugging",
        "objective": "SLO CS-11-C-07 / CS-12-C-04 – Determine ways of debugging code.",
        "prerequisites": "Ability to read simple Python code.",
        "explanation": """
Common errors:
- SyntaxError: missing colon, brackets, quotes
- NameError: using a variable that does not exist
- TypeError: mixing incompatible types (e.g. string + integer)
- IndexError: accessing a list index that does not exist
- Logical errors: code runs but gives wrong result

Good habits:
- Read the error message carefully
- Print intermediate values
- Check variable names and types
""",
        "example": """# Common mistake
age = input("Age: ")
print(age + 5)          # TypeError

# Corrected
age = int(input("Age: "))
print(age + 5)""",
        "common_mistakes": [
            "Ignoring the error message",
            "Changing too many things at once"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – debugging techniques"
    },
    "TOPIC_07": {
        "title": "Turtle Graphics & Libraries",
        "objective": "SLO CS-11-C-03 / CS-11-C-04 – Draw shapes using Turtle and understand libraries.",
        "prerequisites": "Basic loops.",
        "explanation": """
import turtle
t = turtle.Turtle()

t.forward(100)   # move forward
t.right(90)      # turn right 90 degrees
t.left(90)       # turn left

A library is a collection of ready-made functions. Turtle is one example.
""",
        "example": """import turtle
t = turtle.Turtle()
for i in range(4):
    t.forward(100)
    t.right(90)
turtle.done()""",
        "common_mistakes": [
            "Forgetting import turtle",
            "Forgetting turtle.done() so the window closes immediately"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – Turtle library functions"
    },
    "TOPIC_08": {
        "title": "Searching & Sorting",
        "objective": "SLO CS-11-B-02 – Apply common search and sort algorithms.",
        "prerequisites": "Lists and loops.",
        "explanation": """
Linear Search: check every element one by one. Works on unsorted lists.

Binary Search: repeatedly divide the sorted list in half. Much faster but requires sorted data.

Bubble Sort: repeatedly swap adjacent elements that are in the wrong order.
""",
        "example": """def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return i
    return -1""",
        "common_mistakes": [
            "Using Binary Search on an unsorted list",
            "Off-by-one errors in loop limits"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – search and sort algorithms"
    },
    "TOPIC_09": {
        "title": "Flowcharts & Pseudocode",
        "objective": "SLO CS-11-B-01 – Plan and develop computational artifacts such as pseudocode.",
        "prerequisites": "Understanding of sequence, selection and repetition.",
        "explanation": """
Pseudocode is a way of writing the steps of an algorithm in plain English mixed with programming structure.

It helps you think about the logic before writing actual code.
""",
        "example": """START
INPUT n
fact ← 1
FOR i FROM 1 TO n DO
    fact ← fact * i
END FOR
PRINT fact
END""",
        "common_mistakes": [
            "Writing actual Python instead of pseudocode",
            "Missing start/end or unclear steps"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – Create flowchart/pseudocode"
    },
    "TOPIC_10": {
        "title": "Boolean Logic & Karnaugh Maps",
        "objective": "SLO CS-11-A-01 – Understand and apply logic gates and truth tables.",
        "prerequisites": "Basic logic concepts.",
        "explanation": """
AND, OR, NOT, NAND, XOR are basic logic operations.

A truth table shows the output for every possible combination of inputs.

Karnaugh maps help simplify Boolean expressions by grouping adjacent 1s.
""",
        "example": """Truth table for A AND B:

A B | A AND B
0 0 | 0
0 1 | 0
1 0 | 0
1 1 | 1""",
        "common_mistakes": [
            "Incorrect order of rows in truth table",
            "Wrong grouping in Karnaugh map"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – truth tables and Karnaugh maps"
    },
    "TOPIC_11": {
        "title": "Data Visualization",
        "objective": "SLO CS-11-D-03 – Create summary statistics and data visuals.",
        "prerequisites": "Lists and basic Python.",
        "explanation": """
Common chart types required by the curriculum:
- Line graph
- Bar chart
- Pie chart
- Scatter plot
- Box plot

In Python you can use the matplotlib library.
""",
        "example": """import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [3, 6, 9, 12, 15]
plt.plot(x, y)
plt.show()""",
        "common_mistakes": [
            "Forgetting to import matplotlib",
            "Not calling plt.show()"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – scatter/bar/pie/boxplot/line graph"
    },
    "TOPIC_12": {
        "title": "Prototype / MVP & Data Collection",
        "objective": "SLO EN-11-H-01 / EN-12-H-01 / CS-11-G-01",
        "prerequisites": "None.",
        "explanation": """
MVP (Minimum Viable Product) is the simplest version of a product that can still be used and tested with real users.

Data collection methods:
- Interviews (qualitative)
- Surveys (can be quantitative or qualitative)
- Prototypes
- Simulations
""",
        "example": """Interview question examples:
1. What do you like most about the current design?
2. What feature is missing that you need?
3. How easy was it to complete the main task?""",
        "common_mistakes": [
            "Adding too many features to an MVP",
            "Asking only yes/no questions in interviews"
        ],
        "official_source": "Final Computer Science PBA HSSC2024-27.pdf – prototype, MVP and data collection"
    },
}

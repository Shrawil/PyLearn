"""
All lesson content lives in this file.

Topics: example() starts a new topic, so the lesson page shows one topic at a time.
Text before the first example becomes the "Introduction" topic. A lesson with no
examples (older lessons) shows as a single topic.

Layout:
  1. Helpers       - small functions that build examples, exercises and tests
  2. Lessons       - one block per lesson (VARIABLES, IF_ELSE, ...)
  3. Lesson order  - the LESSONS list at the bottom controls the order on the site

To add a lesson: copy a block, give it a new slug, and add it to LESSONS.
"""
from html import escape


# ---------------------------------------------------------------------------
# 1. Helpers
# ---------------------------------------------------------------------------

def case(inputs, expected, call=""):
    """One test for an exercise.

    inputs   - list of strings fed to input(), in order
    expected - exactly what the learner's program must print
    call     - optional extra code run after the learner's code
               (used for function exercises, e.g. "print(add(2, 3))")
    """
    return {"inp": inputs, "out": expected, "add": call}


def exercise(id, title, prompt, starter, cases):
    """One exercise. `id` must be unique across the whole site (it saves progress)."""
    return {"id": id, "title": title, "prompt": prompt, "starter": starter, "cases": cases}


def example(title, explanation, code, output):
    """A worked example: heading, short explanation, code, and what it prints.

    `explanation` may contain simple HTML such as <code>...</code>.
    `code` and `output` are plain text; they are escaped for you.
    """
    return (
        f"<!--topic:{title}-->"
        f"<h3>{title}</h3>"
        f"<p>{explanation}</p>"
        f"<pre>{escape(code.strip())}</pre>"
        f'<div class="out">{escape(output.strip())}</div>'
    )


# ---------------------------------------------------------------------------
# 2. Lessons
# ---------------------------------------------------------------------------

# ----- Lesson 1: Variables and data types -----------------------------------

VARIABLES = {
    "slug": "variables",
    "title": "Variables and data types",
    "blurb": "Store values, know their type, and convert between types.",
    "body": (
        """
        <p>A variable is a name that points to a value. Use <code>=</code> to store one.
        Every value has a <b>data type</b> that decides what it can do.</p>
        <ul>
          <li><code>int</code>: whole numbers, like <code>20</code> or <code>-3</code></li>
          <li><code>float</code>: decimal numbers, like <code>99.5</code></li>
          <li><code>str</code>: text, like <code>"Ninjazz"</code></li>
          <li><code>bool</code>: <code>True</code> or <code>False</code></li>
          <li><code>NoneType</code>: the single value <code>None</code>, meaning "nothing here"</li>
        </ul>
        <p>Use <code>type(value)</code> to ask Python which type a value is.
        The examples below show what each type stores and how to convert between them.</p>
        """
        + example(
            "Numbers: int and float",
            "<code>int</code> stores whole numbers and <code>float</code> stores decimals. "
            "Dividing with <code>/</code> always gives a float.",
            """
age = 20
price = 99.5
print(type(age))
print(type(price))
print(7 / 2)     # normal division
print(7 // 2)    # floor division: drops the decimal part
print(7 % 2)     # remainder
print(2 ** 3)    # power
            """,
            """
<class 'int'>
<class 'float'>
3.5
3
1
8
            """,
        )
        + example(
            "Text: str",
            "A <code>str</code> is text inside quotes (single or double). "
            "You can join, repeat and measure it, and an f-string puts values inside text.",
            """
name = "Ninjazz"
city = 'Lucknow'
age = 20
print(len(name))
print(name.upper())
print(name + " from " + city)
print(f"{name} is {age} years old")
print(name * 3)
            """,
            """
7
NINJAZZ
Ninjazz from Lucknow
Ninjazz is 20 years old
NinjazzNinjazzNinjazz
            """,
        )
        + example(
            "True or False: bool",
            "A <code>bool</code> has only two values. Comparisons produce them, and "
            "<code>and</code>, <code>or</code>, <code>not</code> combine them.",
            """
print(5 > 3)
print(5 == 3)
print(10 > 3 and 10 < 20)
print(not True)
            """,
            """
True
False
True
False
            """,
        )
        + example(
            "Converting between types",
            "Use <code>int()</code>, <code>float()</code> and <code>str()</code> to convert. "
            "Notice that <code>int(3.9)</code> cuts off the decimals instead of rounding. "
            "Also notice that adding two strings joins them, so <code>\"5\" + \"3\"</code> is not 8.",
            """
print(int("42") + 1)
print(str(42) + "!")
print(float("3.5") * 2)
print(int(3.9))
print(round(3.9))
print(float(5))
print("5" + "3")
print(int("5") + int("3"))
            """,
            """
43
42!
7.0
3
4
5.0
53
8
            """,
        )
        + example(
            "Truthy and falsy: converting to bool",
            "<code>bool()</code> turns any value into <code>True</code> or <code>False</code>. "
            "Zero, an empty string and <code>None</code> become <code>False</code>. "
            "Everything else becomes <code>True</code>.",
            """
print(bool(0), bool(""), bool(None))
print(bool(7), bool(-1), bool("hi"), bool("0"))
            """,
            """
False False False
True True True True
            """,
        )
        + example(
            "Changing type, swapping and None",
            "A variable can be given a new value of a different type at any time. "
            "You can assign several variables in one line, which makes swapping easy. "
            "<code>None</code> means a variable has no value yet.",
            """
x = 10
print(type(x))
x = "ten"
print(type(x))

a, b = 1, 2
a, b = b, a
print(a, b)

result = None
print(type(result))
            """,
            """
<class 'int'>
<class 'str'>
2 1
<class 'NoneType'>
            """,
        )
        + "<!--topic:Reading input from the user--><p><code>input()</code> always returns a <code>str</code>. "
          "Convert it with <code>int()</code> or <code>float()</code> before doing maths.</p>"
    ),
    "exercises": [
        exercise(
            "var-1", "Introduce yourself",
            "Follow the steps in the comments. The program should print "
            "<code>Hi, I am NAME and I am AGE</code>.",
            """# 1. Read the name from the user and store it in a variable
# 2. Read the age from the user and store it in a variable
# 3. Print: Hi, I am <name> and I am <age>
""",
            [
                case(["Ninjazz", "20"], "Hi, I am Ninjazz and I am 20"),
                case(["Ravi", "19"], "Hi, I am Ravi and I am 19"),
            ],
        ),
        exercise(
            "var-2", "Rectangle area",
            "Follow the steps in the comments.",
            """# 1. Read the length as a whole number
# 2. Read the width as a whole number
# 3. Multiply them and store the result in a variable called area
# 4. Print the area
""",
            [case(["3", "4"], "12"), case(["10", "5"], "50")],
        ),
        exercise(
            "var-3", "Next year",
            "Text must be converted before you can add to it.",
            """# 1. Read the age from the user (input gives text, so convert it to a number)
# 2. Add 1 to the age
# 3. Print: Next year you will be <new age>
""",
            [
                case(["20"], "Next year you will be 21"),
                case(["35"], "Next year you will be 36"),
            ],
        ),
        exercise(
            "var-4", "Price with tax",
            "Prices can have decimals, so use the right type.",
            """# 1. Read the price as a decimal number
# 2. Add 10% tax: multiply the price by 1.1
# 3. Round the total to 2 decimal places using round(value, 2)
# 4. Print the rounded total
""",
            [case(["200"], "220.0"), case(["99.5"], "109.45")],
        ),
        exercise(
            "var-5", "Type detective",
            "Use <code>type()</code> to check each value.",
            """# Print the type of each value, one per line:
# 1. the whole number 7
# 2. the decimal number 7.0
# 3. the text "7"
# 4. the boolean True
""",
            [case([], "<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>")],
        ),
    ],
}


# ----- Lesson 2: If / elif / else --------------------------------------------

IF_ELSE = {
    "slug": "if-else",
    "title": "If / elif / else",
    "blurb": "Make decisions in code.",
    "body": (
        """
        <p>Code under <code>if</code> runs only when its condition is true.
        The condition is anything that works out to <code>True</code> or <code>False</code>,
        like the <code>bool</code> values from the last lesson.
        Indentation (4 spaces) shows which lines belong to the <code>if</code>.</p>
        <p>Remember: <code>=</code> stores a value, <code>==</code> compares two values.</p>
        """
        + example(
            "if and else",
            "<code>else</code> runs when the condition is false. The last line is not "
            "indented, so it belongs to neither branch and always runs.",
            """
temperature = 32
if temperature > 30:
    print("It's hot")
else:
    print("It's pleasant")
print("Done")
            """,
            """
It's hot
Done
            """,
        )
        + example(
            "Comparison operators",
            "Each comparison gives back a <code>bool</code>: "
            "<code>==</code> equal, <code>!=</code> not equal, <code>&lt;</code> <code>&gt;</code> "
            "<code>&lt;=</code> <code>&gt;=</code>. Text comparison is case sensitive.",
            """
age = 18
print(age == 18)
print(age != 18)
print(age < 21)
print(age >= 18)
print("a" == "A")
            """,
            """
True
False
True
True
False
            """,
        )
        + example(
            "elif: more than two choices",
            "Python checks from the top and stops at the first true branch. "
            "Order matters: with marks of 95, the first check would win and "
            "the others would never run.",
            """
marks = 72
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("D")
            """,
            "C",
        )
        + example(
            "and, or, not",
            "<code>and</code> needs both sides true. <code>or</code> needs at least one. "
            "<code>not</code> flips a bool.",
            """
age = 20
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")
if age < 13 or age > 60:
    print("Discount")
if not has_id:
    print("Show ID")
            """,
            "Entry allowed",
        )
        + example(
            "Nested if and range checks",
            "You can put an <code>if</code> inside another. Python also lets you chain "
            "comparisons, so <code>0 &lt;= score &lt;= 100</code> checks a range in one go.",
            """
score = 85
if 0 <= score <= 100:
    if score >= 40:
        print("Pass")
    else:
        print("Fail")
else:
    print("Invalid score")
print(0 <= score <= 100)
            """,
            """
Pass
True
            """,
        )
        + example(
            "Truthy values and the in keyword",
            "A value can be used directly as a condition. Zero, an empty string and "
            "<code>None</code> count as false, everything else as true. "
            "<code>in</code> checks whether something is inside a string or list.",
            """
name = ""
if name:
    print("Hello", name)
else:
    print("Name is empty")

letter = "e"
if letter in "aeiou":
    print("vowel")
            """,
            """
Name is empty
vowel
            """,
        )
    ),
    "exercises": [
        exercise(
            "if-1", "Pass or fail",
            "Follow the steps in the comments.",
            """# 1. Read the marks as a whole number
# 2. If marks are 40 or more, print Pass
# 3. Otherwise, print Fail
""",
            [case(["72"], "Pass"), case(["40"], "Pass"), case(["39"], "Fail")],
        ),
        exercise(
            "if-2", "Grade",
            "Follow the steps in the comments. Use <code>elif</code>.",
            """# 1. Read the marks as a whole number
# 2. If marks are 90 or more, print A
# 3. Else if marks are 75 or more, print B
# 4. Else if marks are 50 or more, print C
# 5. Otherwise, print D
""",
            [case(["95"], "A"), case(["80"], "B"), case(["50"], "C"), case(["10"], "D")],
        ),
        exercise(
            "if-3", "Even or odd",
            "Hint: the remainder operator <code>%</code> tells you what is left after dividing.",
            """# 1. Read a whole number
# 2. Find the remainder when it is divided by 2
# 3. If the remainder is 0, print Even
# 4. Otherwise, print Odd
""",
            [case(["4"], "Even"), case(["7"], "Odd"), case(["0"], "Even")],
        ),
        exercise(
            "if-4", "Largest of three",
            "Do not use <code>max()</code>. Compare the numbers yourself.",
            """# 1. Read three whole numbers: a, b and c
# 2. If a is at least as big as both b and c, print a
# 3. Else if b is at least as big as c, print b
# 4. Otherwise, print c
""",
            [
                case(["3", "9", "5"], "9"),
                case(["10", "2", "2"], "10"),
                case(["4", "8", "8"], "8"),
                case(["1", "2", "7"], "7"),
            ],
        ),
        exercise(
            "if-5", "Leap year",
            "A year is a leap year if it is divisible by 4 but not by 100, "
            "or if it is divisible by 400.",
            """# 1. Read the year as a whole number
# 2. Check: (divisible by 4 AND NOT divisible by 100) OR divisible by 400
# 3. If the check is true, print Leap year
# 4. Otherwise, print Not a leap year
""",
            [
                case(["2024"], "Leap year"),
                case(["1900"], "Not a leap year"),
                case(["2000"], "Leap year"),
                case(["2023"], "Not a leap year"),
            ],
        ),
    ],
}


# ----- Lesson 3: Match / case ------------------------------------------------

MATCH_CASE = {
    "slug": "match-case",
    "title": "Match / case",
    "blurb": "Pick one path from many.",
    "body": """
        <p><code>match</code> compares one value against several patterns.
        It needs Python 3.10 or newer.</p>
        <pre>color = input()
match color:
    case "red":
        print("Stop")
    case "green" | "go":
        print("Go")
    case _:
        print("Unknown")</pre>
        <p><code>|</code> means "or". <code>case _</code> matches anything left over,
        like <code>else</code>.</p>
    """,
    "exercises": [
        exercise(
            "mat-1", "Day name",
            "Read a day number. Print <code>Monday</code> for 1, <code>Tuesday</code> for 2, "
            "and <code>Sunday</code> for 7. Print <code>Invalid</code> for anything else.",
            'day = int(input())\nmatch day:\n    case 1:\n        print("Monday")\n    # add the other cases\n',
            [
                case(["1"], "Monday"), case(["2"], "Tuesday"),
                case(["7"], "Sunday"), case(["9"], "Invalid"),
            ],
        ),
        exercise(
            "mat-2", "Commands",
            "Read a command. <code>start</code> or <code>go</code> prints <code>Starting</code>, "
            "<code>stop</code> prints <code>Stopping</code>, anything else prints <code>Unknown</code>.",
            "command = input()\n",
            [
                case(["start"], "Starting"), case(["go"], "Starting"),
                case(["stop"], "Stopping"), case(["jump"], "Unknown"),
            ],
        ),
    ],
}


# ----- Lesson 4: For loops ---------------------------------------------------

FOR_LOOPS = {
    "slug": "for-loops",
    "title": "For loops",
    "blurb": "Repeat code for every item in a sequence.",
    "body": (
        """
        <p>A <code>for</code> loop repeats a block of code once for each item in a sequence,
        such as a range of numbers, the letters of a string, or the items of a list.
        Use it when you know how many times to repeat, or when you have a collection to go through.</p>
        <pre>for item in sequence:
    # this indented code runs once per item</pre>
        <p><code>item</code> is the loop variable. It holds the current value in each round.
        As with <code>if</code>, the indented lines belong to the loop.</p>
        """
        + example(
            "range(): counting with numbers",
            "<code>range(stop)</code> counts from 0 up to, but not including, stop. "
            "<code>range(start, stop)</code> picks the start, and "
            "<code>range(start, stop, step)</code> picks the jump size. "
            "A negative step counts down. Here <code>list()</code> is used only to show the numbers.",
            """
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(0, 10, 2)))
print(list(range(5, 0, -1)))
            """,
            """
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[0, 2, 4, 6, 8]
[5, 4, 3, 2, 1]
            """,
        )
        + example(
            "Looping over strings and lists",
            "A string is a sequence of letters and a list is a sequence of items, "
            "so a <code>for</code> loop can walk through either one directly.",
            """
for letter in "code":
    print(letter)

fruits = ["apple", "mango", "kiwi"]
for fruit in fruits:
    print(fruit.upper())
            """,
            """
c
o
d
e
APPLE
MANGO
KIWI
            """,
        )
        + example(
            "The accumulator pattern",
            "Start a variable before the loop, then update it inside the loop. "
            "<code>total += n</code> is a short way to write <code>total = total + n</code>. "
            "This pattern is how you add up, count and average.",
            """
numbers = [4, 8, 15, 16]
total = 0
count = 0
for n in numbers:
    total += n
    if n > 10:
        count += 1
print(total)
print(count)
print(total / len(numbers))
            """,
            """
43
2
10.75
            """,
        )
        + example(
            "Getting the position with enumerate",
            "<code>enumerate()</code> gives you the position and the item together, "
            "so you do not need a separate counter. <code>start=1</code> makes it count from 1.",
            """
names = ["Asha", "Ravi", "Meera"]
for position, name in enumerate(names, start=1):
    print(position, name)
            """,
            """
1 Asha
2 Ravi
3 Meera
            """,
        )
        + example(
            "break and continue",
            "<code>continue</code> skips the rest of this round and jumps to the next item. "
            "<code>break</code> stops the whole loop immediately.",
            """
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print(n)
            """,
            """
1
3
5
7
            """,
        )
        + example(
            "Loops inside loops",
            "A loop inside another loop runs completely for every round of the outer loop. "
            "Here the outer loop picks a number and the inner loop multiplies it by 1, 2 and 3.",
            """
for a in range(1, 3):
    for b in range(1, 4):
        print(a, "x", b, "=", a * b)
            """,
            """
1 x 1 = 1
1 x 2 = 2
1 x 3 = 3
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
            """,
        )
    ),
    "exercises": [
        exercise(
            "for-1", "Count up",
            "Follow the steps in the comments.",
            """# 1. Read n as a whole number
# 2. Loop through the numbers from 1 to n
# 3. Print each number on its own line
""",
            [case(["3"], "1\n2\n3"), case(["5"], "1\n2\n3\n4\n5")],
        ),
        exercise(
            "for-2", "Add them up",
            "Follow the steps in the comments.",
            """# 1. Read n as a whole number
# 2. Create a variable called total and set it to 0
# 3. Loop through the numbers from 1 to n
# 4. Add each number to total
# 5. After the loop ends, print total
""",
            [case(["5"], "15"), case(["10"], "55"), case(["1"], "1")],
        ),
        exercise(
            "for-3", "Multiplication table",
            "Print the table of a number, from 1 to 10, in the format <code>2 x 1 = 2</code>.",
            """# 1. Read a whole number n
# 2. Loop i from 1 to 10
# 3. In each round, print: n x i = <n times i>
#    Example for n = 2: 2 x 1 = 2
""",
            [
                case(["2"], "\n".join(f"2 x {i} = {2 * i}" for i in range(1, 11))),
                case(["7"], "\n".join(f"7 x {i} = {7 * i}" for i in range(1, 11))),
            ],
        ),
        exercise(
            "for-4", "Count the vowels",
            "The word will be all lowercase.",
            """# 1. Read a word
# 2. Create a variable called count and set it to 0
# 3. Loop through each letter of the word
# 4. If the letter is in "aeiou", add 1 to count
# 5. Print count
""",
            [case(["education"], "5"), case(["rhythm"], "0"), case(["python"], "1")],
        ),
        exercise(
            "for-5", "Star triangle",
            "Print a triangle of stars with n rows. Row 1 has one star, row 2 has two, and so on.",
            """# 1. Read n, the number of rows
# 2. Loop row from 1 to n
# 3. In each round, print the "*" character row times
#    Hint: "*" * 3 gives ***
""",
            [case(["3"], "*\n**\n***"), case(["5"], "*\n**\n***\n****\n*****")],
        ),
        exercise(
            "for-6", "Largest of n numbers",
            "Do not use <code>max()</code>. The numbers are typed one per line.",
            """# 1. Read n
# 2. Create a variable named "largest" and store -1 in it
# 3. Loop from 1 to n:
#      read a whole number and store in "num"
#      if it is bigger than largest, store it in largest
# 4. Print largest
""",
            [
                case(["3", "5", "9", "2"], "9"),
                case(["4", "7", "3", "12", "8"], "12"),
                case(["1", "6"], "6"),
            ],
        ),
    ],
}

# ----- Lesson 5: While loops -------------------------------------------------

WHILE_LOOPS = {
    "slug": "while-loops",
    "title": "While loops",
    "blurb": "Repeat until a condition stops being true.",
    "body": (
        """
        <p>A <code>while</code> loop repeats its block as long as a condition stays true.
        Use it when you do not know in advance how many rounds you need.
        (A <code>for</code> loop is better when you have a known list or count.)</p>
        <p>Every <code>while</code> loop has three parts: a variable set up before the loop,
        a condition checked before every round, and an update inside the loop that
        moves the condition toward false.</p>
        <pre>count = 1               # 1. set up
while count &lt;= 3:      # 2. condition
    print(count)
    count += 1          # 3. update</pre>
        <p>If the update is missing, the condition never becomes false and the loop runs
        forever. That is called an infinite loop. On this site it freezes the page,
        so refresh the page if that happens.</p>
        """
        + example(
            "A basic while loop",
            "The condition is checked before each round. When it becomes false, "
            "Python skips the loop and continues with the next unindented line.",
            """
count = 1
while count <= 3:
    print("Round", count)
    count += 1
print("Done")
            """,
            """
Round 1
Round 2
Round 3
Done
            """,
        )
        + example(
            "When you do not know the number of rounds",
            "How many times can you double 100 before passing 1000? "
            "You do not need to work it out. Let the loop count for you.",
            """
savings = 100
months = 0
while savings < 1000:
    savings = savings * 2
    months += 1
print(months)
print(savings)
            """,
            """
4
1600
            """,
        )
        + example(
            "Reading input until a stop signal",
            "A stop value that ends a loop is called a sentinel. Read once before the loop, "
            "then read again at the end of every round. "
            "If the user types 5, 8, 2 and then -1, this is what runs.",
            """
total = 0
number = int(input())
while number >= 0:
    total += number
    number = int(input())
print(total)
            """,
            "15",
        )
        + example(
            "while True with break and continue",
            "<code>while True</code> loops forever until a <code>break</code> runs. "
            "<code>continue</code> jumps straight to the next round. "
            "Update your variable <b>before</b> <code>continue</code>, "
            "or the loop can get stuck.",
            """
attempts = 0
while True:
    attempts += 1
    if attempts % 2 == 1:
        continue
    print("attempt", attempts)
    if attempts >= 6:
        break
            """,
            """
attempt 2
attempt 4
attempt 6
            """,
        )
        + example(
            "Working with digits",
            "<code>n % 10</code> gives the last digit and <code>n // 10</code> removes it. "
            "A <code>while</code> loop can repeat this until no digits are left.",
            """
n = 4821
digits = 0
total = 0
while n > 0:
    total += n % 10
    n = n // 10
    digits += 1
print(digits)
print(total)
            """,
            """
4
15
            """,
        )
    ),
    "exercises": [
        exercise(
            "whi-1", "Countdown",
            "Follow the steps in the comments.",
            """# 1. Read n as a whole number
# 2. While n is greater than 0:
#      print n
#      subtract 1 from n
# 3. After the loop, print Liftoff!
""",
            [case(["3"], "3\n2\n1\nLiftoff!"), case(["1"], "1\nLiftoff!")],
        ),
        exercise(
            "whi-2", "Count until quit",
            "Follow the steps in the comments.",
            """# 1. Create a variable called count and set it to 0
# 2. Read a word
# 3. While the word is not "quit":
#      add 1 to count
#      read the next word
# 4. Print count
""",
            [
                case(["a", "b", "quit"], "2"),
                case(["quit"], "0"),
                case(["x", "y", "z", "quit"], "3"),
            ],
        ),
        exercise(
            "whi-3", "Sum of digits",
            "Do not convert the number to text. Use <code>%</code> and <code>//</code>.",
            """# 1. Read n as a whole number
# 2. Create a variable called total and set it to 0
# 3. While n is greater than 0:
#      add the last digit (n % 10) to total
#      remove the last digit: n = n // 10
# 4. Print total
""",
            [case(["4821"], "15"), case(["7"], "7"), case(["1000"], "1"), case(["999"], "27")],
        ),
        exercise(
            "whi-4", "Password retries",
            "Keep asking until the password is <code>python123</code>.",
            """# 1. Create a variable called attempts and set it to 0
# 2. Repeat forever (while True):
#      read a password from the user
#      add 1 to attempts
#      if the password is "python123", stop the loop with break
# 3. Print: Access granted on attempt <attempts>
""",
            [
                case(["abc", "hello", "python123"], "Access granted on attempt 3"),
                case(["python123"], "Access granted on attempt 1"),
            ],
        ),
        exercise(
            "whi-5", "Double until target",
            "Start at 1 and keep doubling. The result is the first value that reaches the target.",
            """# 1. Read target as a whole number
# 2. Create a variable called value and set it to 1
# 3. While value is less than target, double value
# 4. Print value
""",
            [case(["100"], "128"), case(["1000"], "1024"), case(["1"], "1")],
        ),
        exercise(
            "whi-6", "Reverse a number",
            "Build the reversed number one digit at a time.",
            """# 1. Read n as a whole number
# 2. Create a variable called reversed_n and set it to 0
# 3. While n is greater than 0:
#      take the last digit with n % 10
#      put it at the end: reversed_n = reversed_n * 10 + last digit
#      remove the last digit
# 4. Print reversed_n
""",
            [case(["1234"], "4321"), case(["7"], "7"), case(["1200"], "21")],
        ),
    ],
}


# ----- Lesson 6: Functions ---------------------------------------------------

FUNCTIONS = {
    "slug": "functions",
    "title": "Functions (def)",
    "blurb": "Package code you can name and reuse.",
    "body": (
        """
        <p>A function is a named block of code that you write once and use many times.
        <code>def</code> creates it, <b>parameters</b> are the inputs it needs,
        and <code>return</code> sends a result back to the code that called it.</p>
        <pre>def function_name(parameter1, parameter2):
    # indented code runs when the function is called
    return result</pre>
        <p>Defining a function does not run it. The code inside only runs when you
        <b>call</b> the function by writing its name with parentheses.</p>
        """
        + example(
            "Defining and calling",
            "Write the function once, then call it as many times as you like.",
            """
def greet():
    print("Hello!")

greet()
greet()
            """,
            """
Hello!
Hello!
            """,
        )
        + example(
            "Parameters",
            "A parameter is a variable that receives a value when the function is called. "
            "The value you pass in is called an argument.",
            """
def greet(name):
    print("Hello,", name)

greet("Ninjazz")
greet("Ravi")
            """,
            """
Hello, Ninjazz
Hello, Ravi
            """,
        )
        + example(
            "return vs print",
            "<code>return</code> hands a value back so you can store it or use it in maths. "
            "<code>print</code> only shows text. A function with no <code>return</code> "
            "gives back <code>None</code>.",
            """
def add(a, b):
    return a + b

result = add(2, 3)
print(result)
print(add(10, 5) * 2)

def show(a, b):
    print(a + b)

x = show(2, 3)
print(x)
            """,
            """
5
30
5
None
            """,
        )
        + example(
            "Default values and keyword arguments",
            "A default value is used when the caller leaves that argument out. "
            "You can also pass arguments by name, in any order.",
            """
def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(2, 3))
print(power(exponent=4, base=2))
            """,
            """
25
8
16
            """,
        )
        + example(
            "Functions that make decisions",
            "Functions can return <code>True</code> or <code>False</code>, "
            "and one function can call another.",
            """
def is_even(n):
    return n % 2 == 0

def describe(n):
    if is_even(n):
        return "even"
    return "odd"

print(is_even(10))
print(describe(7))
            """,
            """
True
odd
            """,
        )
        + example(
            "Scope: variables inside a function",
            "A variable created inside a function exists only while the function runs. "
            "It is separate from a variable outside with the same name.",
            """
def change():
    x = 5
    print("inside", x)

x = 10
change()
print("outside", x)
            """,
            """
inside 5
outside 10
            """,
        )
    ),
    "exercises": [
        exercise(
            "def-1", "Add two numbers",
            "Write the function yourself. The tests call it for you.",
            """# 1. Define a function called add that takes two parameters: a and b
# 2. Inside it, return the sum of a and b
""",
            [
                case([], "5", call="print(add(2, 3))"),
                case([], "0", call="print(add(-1, 1))"),
                case([], "3.0", call="print(add(2.5, 0.5))"),
            ],
        ),
        exercise(
            "def-2", "Even or odd",
            "Return a bool. Do not print inside the function.",
            """# 1. Define a function called is_even that takes one parameter: n
# 2. Return True if n divided by 2 leaves remainder 0
# 3. Otherwise return False
""",
            [
                case([], "True False", call="print(is_even(4), is_even(7))"),
                case([], "True", call="print(is_even(0))"),
            ],
        ),
        exercise(
            "def-3", "Greeting with a default",
            "The function must return the text, not print it.",
            """# 1. Define a function called greet with parameters name and greeting
#    Give greeting the default value "Hello"
# 2. Return the text: <greeting>, <name>!
#    Example: Hello, Ravi!
""",
            [
                case([], "Hello, Ravi!", call='print(greet("Ravi"))'),
                case([], "Namaste, Meera!", call='print(greet("Meera", "Namaste"))'),
            ],
        ),
        exercise(
            "def-4", "Largest of three",
            "Do not use <code>max()</code>.",
            """# 1. Define a function called largest that takes a, b and c
# 2. Create a variable called best and set it to a
# 3. If b is bigger than best, set best to b
# 4. If c is bigger than best, set best to c
# 5. Return best
""",
            [
                case([], "9", call="print(largest(3, 9, 5))"),
                case([], "10", call="print(largest(10, 2, 2))"),
                case([], "7", call="print(largest(1, 2, 7))"),
            ],
        ),
        exercise(
            "def-5", "Count vowels",
            "The word will be all lowercase. Combine a function with a loop.",
            """# 1. Define a function called count_vowels that takes one parameter: word
# 2. Create a variable called count and set it to 0
# 3. Loop through each letter of word
# 4. If the letter is in "aeiou", add 1 to count
# 5. Return count
""",
            [
                case([], "5", call='print(count_vowels("education"))'),
                case([], "0", call='print(count_vowels("sky"))'),
                case([], "4", call='print(count_vowels("queue"))'),
            ],
        ),
        exercise(
            "def-6", "Prime check",
            "A prime number is greater than 1 and divisible only by 1 and itself.",
            """# 1. Define a function called is_prime that takes one parameter: n
# 2. If n is less than 2, return False
# 3. Loop i through the numbers from 2 up to n - 1
# 4.   If n is divisible by i (n % i == 0), return False
# 5. After the loop ends, return True
""",
            [
                case([], "False True False True", call="print(is_prime(1), is_prime(2), is_prime(9), is_prime(13))"),
                case([], "True False", call="print(is_prime(97), is_prime(100))"),
            ],
        ),
    ],
}

# ---------------------------------------------------------------------------
# 3. Lesson order (this is the order shown on the site)
# ---------------------------------------------------------------------------

LESSONS = [VARIABLES, IF_ELSE, MATCH_CASE, FOR_LOOPS, WHILE_LOOPS, FUNCTIONS]

BY_SLUG = {lesson["slug"]: lesson for lesson in LESSONS}
ALL_IDS = {ex["id"] for lesson in LESSONS for ex in lesson["exercises"]}
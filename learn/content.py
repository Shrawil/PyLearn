"""
All lesson content lives in this file.

Topics: example() and topic() start a new topic, so the lesson page shows one
topic at a time. Text before the first marker becomes the "Introduction" topic.

Layout:
  1. Helpers       - small functions that build topics, callouts, tables,
                     examples, exercises and test cases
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


def exercise(id, title, prompt, starter, cases, hint="", level="Core"):
    """One exercise. `id` must be unique across the whole site (it saves progress)."""
    return {
        "id": id,
        "title": title,
        "prompt": prompt,
        "starter": starter,
        "cases": cases,
        "hint": hint,
        "level": level,
    }


def callout(kind, title, body):
    """A highlighted note box. `kind` is one of: 'tip', 'warn', 'try'."""
    return (
        f'<div class="callout {escape(kind)}">'
        f"<b>{escape(title)}</b>"
        f"<p>{body}</p>"
        f"</div>"
    )


def table(headers, rows):
    """A compact HTML table for cheat sheets and dry-run trace tables."""
    head_html = "".join(f"<th>{h}</th>" for h in headers)
    body_html = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
        for row in rows
    )
    return (
        '<div class="tbl-wrap"><table class="tbl">'
        f"<thead><tr>{head_html}</tr></thead>"
        f"<tbody>{body_html}</tbody>"
        "</table></div>"
    )


def topic(title, html):
    """Start a standalone lesson step with a title and HTML body."""
    return f"<!--topic:{title}--><h3>{escape(title)}</h3>{html}"


def example(title, explanation, code, output, note=""):
    """A worked example: heading, short explanation, code, output, and optional note.

    `explanation` and `note` may contain simple HTML such as <code>...</code>.
    `code` and `output` are plain text; they are escaped for you.
    """
    note_html = f'<div class="note"><b>Why it works:</b> {note}</div>' if note else ""
    return (
        f"<!--topic:{title}-->"
        f"<h3>{escape(title)}</h3>"
        f"<p>{explanation}</p>"
        f"<pre>{escape(code.strip())}</pre>"
        f'<div class="out">{escape(output.strip())}</div>'
        f"{note_html}"
    )


def recap(points):
    """A final Key Takeaways step placed right before Practice."""
    items = "".join(f"<li>{p}</li>" for p in points)
    return topic(
        "Key takeaways",
        f'<p>Review these before jumping into the practice exercises:</p>'
        f'<ul class="checklist">{items}</ul>'
        + callout(
            "try",
            "How to tackle the exercises",
            "Read the comments first, solve the problem step by step, click <b>Run</b> "
            "to inspect your output, then click <b>Check answer</b>. If you get stuck, "
            "open the optional <b>Hint</b> box below the prompt.",
        ),
    )


# ---------------------------------------------------------------------------
# 2. Lessons
# ---------------------------------------------------------------------------

# ----- Lesson 1: Variables and data types -----------------------------------

VARIABLES = {
    "slug": "variables",
    "title": "Variables and data types",
    "blurb": "Store values, know their type, read input, and convert between types.",
    "body": (
        """
        <p>A <b>variable</b> is a named label that points to a value in memory.
        Use <code>=</code> (assignment) to store a value. Every value in Python has a
        <b>data type</b> that controls what operations make sense on it.</p>
        """
        + table(
            ["Type", "What it stores", "Examples"],
            [
                ["<code>int</code>", "Whole numbers (no decimal point)", "<code>20</code>, <code>0</code>, <code>-3</code>"],
                ["<code>float</code>", "Decimal numbers", "<code>99.5</code>, <code>3.0</code>, <code>-0.25</code>"],
                ["<code>str</code>", "Text inside quotes", '<code>"Ninjazz"</code>, <code>\'hi\'</code>'],
                ["<code>bool</code>", "Logical truth value", "<code>True</code>, <code>False</code>"],
                ["<code>NoneType</code>", "Represents &ldquo;no value yet&rdquo;", "<code>None</code>"],
            ],
        )
        + """
        <p>Think of the 4-step workflow for almost every beginner program:</p>
        <ol>
          <li><b>Input</b> &mdash; read data from the user with <code>input()</code></li>
          <li><b>Convert</b> &mdash; turn text into <code>int</code> or <code>float</code> if you need maths</li>
          <li><b>Process</b> &mdash; calculate or combine values using variables</li>
          <li><b>Output</b> &mdash; show the result with <code>print()</code></li>
        </ol>
        <p>Use <code>type(value)</code> anytime you are unsure what kind of value a variable holds.</p>
        """
        + example(
            "Numbers: int and float",
            "<code>int</code> stores whole numbers and <code>float</code> stores decimals. "
            "Notice that normal division <code>/</code> <em>always</em> returns a <code>float</code>, "
            "even when the answer is a whole number.",
            """
age = 20
price = 99.5
print(type(age))
print(type(price))
print(7 / 2)     # normal division (always float)
print(7 // 2)    # floor division (drops the decimal part)
print(7 % 2)     # remainder (modulo)
print(2 ** 3)    # exponent (2 to the power 3)
print(6 / 2)     # still a float: 3.0
            """,
            """
<class 'int'>
<class 'float'>
3.5
3
1
8
3.0
            """,
            "<code>//</code> and <code>%</code> are great partners: for <code>130</code> minutes, "
            "<code>130 // 60</code> gives <code>2</code> hours and <code>130 % 60</code> gives <code>10</code> leftover minutes.",
        )
        + example(
            "Text: str",
            "A <code>str</code> is text inside single or double quotes. "
            "You can measure its length, change its case, index individual characters, "
            "and place variables directly inside an <b>f-string</b> (<code>f\"...\"</code>).",
            """
name = "Ninjazz"
city = 'Lucknow'
age = 20
print(len(name))
print(name.upper())
print(name[0], name[-1])   # first and last character
print(name + " from " + city)
print(f"{name} is {age} years old")
print(name * 3)
            """,
            """
7
NINJAZZ
N z
Ninjazz from Lucknow
Ninjazz is 20 years old
NinjazzNinjazzNinjazz
            """,
            "Character positions start at <code>0</code>. Negative index <code>-1</code> counts from the end of the string.",
        )
        + example(
            "True or False: bool",
            "A <code>bool</code> has only two values: <code>True</code> and <code>False</code> "
            "(capital first letter!). Comparisons produce booleans, and "
            "<code>and</code>, <code>or</code>, <code>not</code> combine them.",
            """
print(5 > 3)
print(5 == 3)
print(10 > 3 and 10 < 20)
print(5 == 3 or 5 > 3)
print(not True)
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
            "Converting between types",
            "Use <code>int()</code>, <code>float()</code> and <code>str()</code> to convert values. "
            "Watch out: <code>int(3.9)</code> <em>cuts off</em> the decimal part instead of rounding, "
            "and adding two strings <em>joins</em> them instead of doing maths.",
            """
print(int("42") + 1)
print(str(42) + "!")
print(float("3.5") * 2)
print(int(3.9))
print(round(3.9))
print(round(3.14159, 2))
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
3.14
5.0
53
8
            """,
            "Converting <code>\"5\" + \"3\"</code> gives <code>\"53\"</code> because Python sees two strings. Convert first when doing arithmetic.",
        )
        + example(
            "Truthy and falsy: converting to bool",
            "<code>bool()</code> turns any value into <code>True</code> or <code>False</code>. "
            "Zero (<code>0</code>, <code>0.0</code>), an empty string (<code>\"\"</code>) and <code>None</code> become <code>False</code>. "
            "Almost everything else becomes <code>True</code>.",
            """
print(bool(0), bool(""), bool(None))
print(bool(7), bool(-1), bool("hi"), bool("0"))
            """,
            """
False False False
True True True True
            """,
            'Notice that <code>"0"</code> is <code>True</code> because it is a non-empty string with 1 character!',
        )
        + example(
            "Changing type, swapping and None",
            "Variables in Python are dynamically typed, so the same name can later point to a value of a different type. "
            "Multiple assignment lets you swap two values in one clean line.",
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
            "In <code>a, b = b, a</code>, Python evaluates the whole right side (<code>2, 1</code>) first, then unpacks it into <code>a</code> and <code>b</code>.",
        )
        + example(
            "Reading input from the user",
            "<code>input()</code> <b>always</b> returns a <code>str</code>, even if the user types digits. "
            "Suppose the user types <code>Ravi</code> and then <code>19</code>:",
            """
name = input()
age = int(input())
print(type(name), type(age))
print(f"Next year {name} will be {age + 1}")
            """,
            """
<class 'str'> <class 'int'>
Next year Ravi will be 20
            """,
            "Wrap <code>input()</code> in <code>int()</code> for whole numbers or <code>float()</code> for decimals.",
        )
        + topic(
            "Naming rules and common mistakes",
            "<p>Good variable names explain what the value means so future-you can read the code fast.</p>"
            + table(
                ["Good name", "Bad / invalid name", "Why"],
                [
                    ["<code>student_age</code>", "<code>student age</code>", "Spaces are not allowed; use underscores"],
                    ["<code>item2</code>", "<code>2item</code>", "Names cannot start with a digit"],
                    ["<code>total_price</code>", "<code>class</code>", "Avoid Python keywords like <code>if</code>, <code>for</code>, <code>class</code>"],
                    ["<code>score</code>", "<code>x1</code>", "Descriptive names make logic easier to debug"],
                ],
            )
            + callout(
                "warn",
                "Watch out for these 3 beginner bugs",
                "<b>1.</b> <code>\"Age: \" + 20</code> causes a <code>TypeError</code> &mdash; use an f-string or <code>str(20)</code>.<br>"
                "<b>2.</b> <code>int(\"3.5\")</code> causes a <code>ValueError</code> &mdash; convert with <code>float(\"3.5\")</code> first.<br>"
                "<b>3.</b> Variable names are case-sensitive: <code>Age</code> and <code>age</code> are two different variables.",
            ),
        )
        + recap([
            "Variables point to values created with <code>=</code>; pick clear <code>snake_case</code> names.",
            "Know the 5 core types: <code>int</code>, <code>float</code>, <code>str</code>, <code>bool</code>, <code>NoneType</code>.",
            "<code>input()</code> always returns a <code>str</code> &mdash; convert it with <code>int()</code> or <code>float()</code> before maths.",
            "Use <code>/</code> for decimal division, <code>//</code> for floor division, <code>%</code> for remainder, and <code>**</code> for powers.",
            "Use f-strings like <code>f\"Hi {name}\"</code> to combine text and variables cleanly.",
        ])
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
            hint='Try an f-string: print(f"Hi, I am {name} and I am {age}")',
            level="Starter",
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
            hint="Convert both inputs with int(input()) before multiplying.",
            level="Starter",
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
            hint='age = int(input()), then print(f"Next year you will be {age + 1}")',
            level="Starter",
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
            hint="Use float(input()) so decimal inputs like 99.5 work.",
            level="Core",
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
            hint="Call print(type(7)), print(type(7.0)), and so on.",
            level="Core",
        ),
        exercise(
            "var-6", "Swap two values",
            "Read two inputs, swap the variables themselves, and print them separated by a space.",
            """# 1. Read value a
# 2. Read value b
# 3. Swap a and b
# 4. Print a and b on one line (separated by a space)
""",
            [case(["apple", "mango"], "mango apple"), case(["1", "9"], "9 1")],
            hint="In Python you can swap in one line: a, b = b, a",
            level="Core",
        ),
        exercise(
            "var-7", "Minutes to hours",
            "Convert total minutes into hours and remaining minutes in the format <code>2h 10m</code>.",
            """# 1. Read total_minutes as a whole number
# 2. Compute hours using floor division //
# 3. Compute leftover minutes using remainder %
# 4. Print in the format: <hours>h <minutes>m
""",
            [case(["130"], "2h 10m"), case(["45"], "0h 45m"), case(["120"], "2h 0m")],
            hint='hours = total_minutes // 60 and mins = total_minutes % 60. Print f"{hours}h {mins}m".',
            level="Core",
        ),
        exercise(
            "var-8", "Split the bill",
            "Read the bill amount, tip percentage, and number of people. Print what each person pays, rounded to 2 decimal places.",
            """# 1. Read bill as a float
# 2. Read tip_percent as a float (e.g. 10 means 10%)
# 3. Read people as an int
# 4. Total = bill * (1 + tip_percent / 100)
# 5. Print round(total / people, 2)
""",
            [case(["1000", "10", "4"], "275.0"), case(["500", "15", "3"], "191.67")],
            hint="Follow the exact formula in the comments and pass total / people to round(..., 2).",
            level="Challenge",
        ),
        exercise(
            "var-9", "Word report",
            "Read a single word and print 4 lines: uppercase version, length, first letter, and last letter.",
            """# 1. Read a word
# 2. Print the word in UPPERCASE
# 3. Print its length
# 4. Print its first letter
# 5. Print its last letter
""",
            [
                case(["python"], "PYTHON\n6\np\nn"),
                case(["Code"], "CODE\n4\nC\ne"),
            ],
            hint="Use word.upper(), len(word), word[0], and word[-1].",
            level="Challenge",
        ),
    ],
}


# ----- Lesson 2: If / elif / else --------------------------------------------

IF_ELSE = {
    "slug": "if-else",
    "title": "If / elif / else",
    "blurb": "Make decisions in code using conditions and logical operators.",
    "body": (
        """
        <p>Programs become useful when they can choose different actions depending on the data.
        Code under <code>if</code> runs <b>only</b> when its condition evaluates to <code>True</code>.
        Python uses <b>indentation</b> (4 spaces) to know which lines belong inside a branch.</p>
        <pre>if condition:
    # runs when condition is True
elif other_condition:
    # runs when the first was False and this one is True
else:
    # runs when none of the above matched</pre>
        <p>Mental model: Python walks from the top down like a checklist, enters the
        <b>first</b> matching branch, and skips all the rest.</p>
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
            "Change <code>temperature</code> to <code>25</code> and only the <code>else</code> branch would run, followed by <code>Done</code>.",
        )
        + example(
            "Comparison operators",
            "Every comparison returns a <code>bool</code>. "
            "Text comparisons are <b>case-sensitive</b>: <code>\"a\"</code> and <code>\"A\"</code> are not equal.",
            """
age = 18
print(age == 18)   # equal to
print(age != 18)   # not equal to
print(age < 21)    # less than
print(age >= 18)   # greater than or equal to
print("a" == "A")
            """,
            """
True
False
True
True
False
            """,
            "Do not confuse <code>=</code> (assign a value) with <code>==</code> (compare two values).",
        )
        + example(
            "elif: more than two choices",
            "Python checks from top to bottom and stops at the <b>first</b> true branch. "
            "Order your checks from strictest (highest) to broadest (lowest).",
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
            "If you put <code>marks &gt;= 50</code> first, a score of <code>95</code> would wrongly print <code>C</code> and never reach <code>90</code>!",
        )
        + example(
            "and, or, not",
            "Combine multiple conditions into one check using logical operators:",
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
            "<code>and</code> needs <b>both</b> sides true. <code>or</code> needs <b>at least one</b> side true. <code>not</code> flips the result.",
        )
        + topic(
            "Truth table for logical operators",
            "<p>Use this quick reference whenever a combined condition surprises you:</p>"
            + table(
                ["<code>A</code>", "<code>B</code>", "<code>A and B</code>", "<code>A or B</code>", "<code>not A</code>"],
                [
                    ["<code>True</code>", "<code>True</code>", "<code>True</code>", "<code>True</code>", "<code>False</code>"],
                    ["<code>True</code>", "<code>False</code>", "<code>False</code>", "<code>True</code>", "<code>False</code>"],
                    ["<code>False</code>", "<code>True</code>", "<code>False</code>", "<code>True</code>", "<code>True</code>"],
                    ["<code>False</code>", "<code>False</code>", "<code>False</code>", "<code>False</code>", "<code>True</code>"],
                ],
            )
            + callout(
                "tip",
                "Short-circuit tip",
                "In <code>a and b</code>, if <code>a</code> is <code>False</code> Python stops immediately. "
                "That makes guards like <code>b != 0 and a / b &gt; 2</code> completely safe from divide-by-zero errors!",
            ),
        )
        + example(
            "Nested if and range checks",
            "You can place an <code>if</code> inside another <code>if</code>. "
            "Python also supports chained comparisons like <code>0 &lt;= score &lt;= 100</code>.",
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
            "Chained comparisons read just like maths and are easier to scan than <code>score &gt;= 0 and score &lt;= 100</code>.",
        )
        + example(
            "Truthy values and the in keyword",
            "Any value can act as a condition. Zero, <code>\"\"</code>, and <code>None</code> act like <code>False</code>. "
            "<code>in</code> checks whether an item exists inside text or a collection.",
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
        + example(
            "One-line conditional expression",
            "For very short either/or assignments, Python lets you write a conditional expression on a single line.",
            """
age = 17
status = "Adult" if age >= 18 else "Minor"
print(status)
            """,
            "Minor",
            "Keep one-line expressions simple. For anything with <code>elif</code> or multiple lines, use a normal <code>if</code> block.",
        )
        + topic(
            "Common mistakes to avoid",
            callout(
                "warn",
                "Check these before running",
                "<b>1. Forgetting the colon <code>:</code></b> at the end of <code>if</code>, <code>elif</code>, or <code>else</code>.<br>"
                "<b>2. Using <code>=</code> instead of <code>==</code></b> in a condition (Python raises a <code>SyntaxError</code>).<br>"
                "<b>3. Writing <code>if x == 1 or 2:</code></b> &mdash; Python reads this as <code>(x == 1) or (2)</code>, which is <em>always</em> true! "
                "Write <code>if x == 1 or x == 2:</code> or <code>if x in (1, 2):</code>.<br>"
                "<b>4. Wrong <code>elif</code> order</b> &mdash; always put narrower or larger thresholds first.",
            ),
        )
        + recap([
            "Use <code>if</code> / <code>elif</code> / <code>else</code> with a trailing <code>:</code> and 4-space indentation.",
            "Remember <code>=</code> stores a value, while <code>==</code> compares two values.",
            "Only the <b>first</b> true branch in an <code>if/elif/else</code> chain runs.",
            "Combine checks carefully with <code>and</code>, <code>or</code>, <code>not</code>, and chained ranges like <code>1 &lt;= n &lt;= 10</code>.",
            "Use <code>in</code> to test membership and truthy/falsy rules to detect empty text.",
        ])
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
            hint="Use >= so that a score of exactly 40 prints Pass.",
            level="Starter",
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
            hint="Check 90 first, then 75, then 50, then else.",
            level="Starter",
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
            hint="Check n % 2 == 0.",
            level="Starter",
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
            hint="Use >= so ties like 4, 8, 8 still return the right answer.",
            level="Core",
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
            hint="(year % 4 == 0 and year % 100 != 0) or year % 400 == 0",
            level="Core",
        ),
        exercise(
            "if-6", "Number sign",
            "Read a whole number and print <code>Positive</code>, <code>Negative</code>, or <code>Zero</code>.",
            """# 1. Read n as a whole number
# 2. Print Positive if n > 0, Negative if n < 0, otherwise Zero
""",
            [case(["12"], "Positive"), case(["-5"], "Negative"), case(["0"], "Zero")],
            hint="Use if / elif / else checking > 0 and < 0.",
            level="Core",
        ),
        exercise(
            "if-7", "Ticket price",
            "Under 5: <code>Free</code>. Ages 5 to 17: <code>100</code>. "
            "Ages 18 to 59: <code>200</code>. Age 60 or more: <code>120</code>.",
            """# 1. Read age as a whole number
# 2. Use chained ranges or ordered if/elif/else to print the ticket price
""",
            [case(["3"], "Free"), case(["12"], "100"), case(["30"], "200"), case(["65"], "120")],
            hint="Try: if age < 5: ... elif age <= 17: ... elif age <= 59: ... else: ...",
            level="Core",
        ),
        exercise(
            "if-8", "Login check",
            "Print <code>Welcome</code> only if username is <code>admin</code> and password is <code>secret</code>. "
            "Otherwise print <code>Denied</code>.",
            """# 1. Read username
# 2. Read password
# 3. Check BOTH values using and
""",
            [
                case(["admin", "secret"], "Welcome"),
                case(["admin", "wrong"], "Denied"),
                case(["user", "secret"], "Denied"),
            ],
            hint='if username == "admin" and password == "secret":',
            level="Core",
        ),
        exercise(
            "if-9", "Triangle classifier",
            "Read three positive whole numbers <code>a</code>, <code>b</code>, <code>c</code>. "
            "First check if they can form a triangle (sum of any two sides &gt; the third). "
            "If not, print <code>Invalid</code>. Otherwise print <code>Equilateral</code>, "
            "<code>Isosceles</code>, or <code>Scalene</code>.",
            """# 1. Read a, b, c as whole numbers
# 2. If NOT (a + b > c and a + c > b and b + c > a), print Invalid
# 3. Else if all three are equal, print Equilateral
# 4. Else if any two are equal, print Isosceles
# 5. Otherwise print Scalene
""",
            [
                case(["1", "2", "10"], "Invalid"),
                case(["5", "5", "5"], "Equilateral"),
                case(["5", "5", "8"], "Isosceles"),
                case(["3", "4", "5"], "Scalene"),
            ],
            hint="Check the Invalid condition first, then a == b == c, then a == b or b == c or a == c.",
            level="Challenge",
        ),
    ],
}


# ----- Lesson 3: Match / case ------------------------------------------------

MATCH_CASE = {
    "slug": "match-case",
    "title": "Match / case",
    "blurb": "Pick one clean path from many values or patterns.",
    "body": (
        """
        <p>When you are comparing <b>one value</b> against many specific possibilities,
        a long chain of <code>elif x == ...</code> can feel noisy.
        Python 3.10 introduced <b>structural pattern matching</b> with <code>match</code> and <code>case</code>.</p>
        <pre>match value:
    case pattern_1:
        # runs when value matches pattern_1
    case pattern_2 | pattern_3:
        # runs when value matches either pattern
    case _:
        # wildcard: catches everything else</pre>
        <p>Unlike C or Java's <code>switch</code>, Python does <b>not</b> fall through to the next case.
        Once a case matches, Python runs its block and exits the <code>match</code> automatically.</p>
        """
        + example(
            "Basic match / case",
            "Python checks each <code>case</code> from top to bottom and runs the first one that matches.",
            """
color = "red"
match color:
    case "red":
        print("Stop")
    case "yellow":
        print("Slow down")
    case "green":
        print("Go")
    case _:
        print("Unknown")
            """,
            "Stop",
            "<code>case _:</code> acts like <code>else</code>. Putting it last ensures it only catches values that matched nothing above.",
        )
        + example(
            "Combining patterns with |",
            "The pipe symbol <code>|</code> means &ldquo;or&rdquo; inside a <code>case</code>. "
            "It keeps related options grouped together cleanly.",
            """
day = "Saturday"
match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case _:
        print("Not a day")
            """,
            "Weekend",
            "Compare how readable <code>case \"Saturday\" | \"Sunday\":</code> is versus repeating <code>day == ...</code> multiple times.",
        )
        + example(
            "Matching numbers and status codes",
            "<code>match</code> works with integers just as easily as strings. "
            "Remember to convert <code>input()</code> with <code>int()</code> if you are matching numbers!",
            """
code = 404
match code:
    case 200 | 201:
        print("Success")
    case 404:
        print("Not Found")
    case 500 | 502 | 503:
        print("Server Error")
    case _:
        print("Other")
            """,
            "Not Found",
            "<code>\"404\"</code> (string) will <b>not</b> match <code>case 404:</code> (int). Types must match.",
        )
        + example(
            "Guards: adding an if condition",
            "You can capture the matched value in a variable name and add an extra <code>if</code> "
            "check (called a <b>guard</b>) right on the <code>case</code> line.",
            """
score = 84
match score:
    case s if s >= 90:
        print("Excellent")
    case s if s >= 75:
        print("Very Good")
    case s if s >= 50:
        print("Pass")
    case _:
        print("Needs work")
            """,
            "Very Good",
            "Here <code>s</code> binds to the value of <code>score</code>, then Python checks the <code>if</code> condition before entering that branch.",
        )
        + example(
            "Matching tuples and coordinates",
            "<code>match</code> shines when you inspect more than one value together as a tuple. "
            "It can both match fixed values like <code>0</code> <em>and</em> capture the other value in a variable.",
            """
point = (0, 5)
match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print(f"On X-axis at {x}")
    case (0, y):
        print(f"On Y-axis at {y}")
    case (x, y):
        print(f"At ({x}, {y})")
            """,
            "On Y-axis at 5",
            "Case order matters! <code>case (0, 0):</code> must come <b>before</b> <code>case (x, 0):</code> and <code>case (0, y):</code>.",
        )
        + topic(
            "match / case vs if / elif",
            "<p>Both tools pick a branch, so choose whichever reads clearest:</p>"
            + table(
                ["Situation", "Best choice"],
                [
                    ["Comparing one value to exact options (commands, days, status codes)", "<code>match / case</code>"],
                    ["Matching tuples or pairs of values like <code>(x, y)</code>", "<code>match / case</code>"],
                    ["Simple yes/no check or a couple of range conditions", "<code>if / elif / else</code>"],
                    ["Combining several unrelated variables with <code>and</code>/<code>or</code>", "<code>if / elif / else</code>"],
                ],
            )
            + callout(
                "warn",
                "Watch out for these common mistakes",
                "<b>1. Bare variable names capture anything!</b> Writing <code>case red:</code> without quotes matches <em>every</em> value and stores it in <code>red</code>. Always quote strings: <code>case \"red\":</code>.<br>"
                "<b>2. Put <code>case _:</code> last</b> &mdash; nothing after it will ever run.<br>"
                "<b>3. Python version</b> &mdash; <code>match / case</code> requires Python 3.10 or newer.",
            ),
        )
        + recap([
            "Use <code>match value:</code> followed by indented <code>case</code> blocks (Python 3.10+).",
            "Group multiple options with <code>|</code> and handle leftovers with <code>case _:</code>.",
            "Always quote text patterns like <code>case \"go\":</code> &mdash; unquoted names act as capture variables.",
            "Add guards with <code>case x if condition:</code> when you need range or rule checks.",
            "Match tuples like <code>(x, y)</code> to handle combinations cleanly; put specific cases first.",
        ])
    ),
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
            hint="Add case 2:, case 7:, and case _: at the bottom.",
            level="Starter",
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
            hint='Use case "start" | "go": for the first pattern.',
            level="Starter",
        ),
        exercise(
            "mat-3", "Season finder",
            "Read a month number (1&ndash;12). Print <code>Winter</code> (12, 1, 2), "
            "<code>Spring</code> (3, 4, 5), <code>Summer</code> (6, 7, 8), "
            "<code>Autumn</code> (9, 10, 11), or <code>Invalid</code>.",
            "# 1. Read month as an int\n# 2. Use match with | patterns for each season\n",
            [
                case(["1"], "Winter"), case(["4"], "Spring"),
                case(["7"], "Summer"), case(["10"], "Autumn"),
                case(["13"], "Invalid"),
            ],
            hint="Group months like: case 12 | 1 | 2:",
            level="Core",
        ),
        exercise(
            "mat-4", "Simple calculator",
            "Read two whole numbers <code>a</code> and <code>b</code>, then an operator "
            "(<code>+</code>, <code>-</code>, <code>*</code>, or <code>/</code>). "
            "For division by 0 print <code>Cannot divide by zero</code>. "
            "For any other operator print <code>Unknown operator</code>.",
            """# 1. Read a (int), b (int), op (str)
# 2. Match op against "+", "-", "*", "/" and _
#    Note: for "/", check if b == 0 first
""",
            [
                case(["10", "5", "+"], "15"),
                case(["10", "5", "-"], "5"),
                case(["10", "5", "*"], "50"),
                case(["10", "4", "/"], "2.5"),
                case(["10", "0", "/"], "Cannot divide by zero"),
                case(["10", "5", "%"], "Unknown operator"),
            ],
            hint='Inside case "/": use if b == 0: print("Cannot divide by zero") else: print(a / b).',
            level="Core",
        ),
        exercise(
            "mat-5", "HTTP status label",
            "Read a status code (int). Print <code>OK</code> for 200/201, <code>Redirect</code> for 301/302, "
            "<code>Not Found</code> for 404, <code>Server Error</code> for 500/502/503, and <code>Other</code> otherwise.",
            "# 1. Read code as an int\n# 2. Use match with | patterns\n",
            [
                case(["200"], "OK"),
                case(["201"], "OK"),
                case(["302"], "Redirect"),
                case(["404"], "Not Found"),
                case(["503"], "Server Error"),
                case(["418"], "Other"),
            ],
            hint="Combine related status codes with |, e.g. case 500 | 502 | 503:",
            level="Core",
        ),
        exercise(
            "mat-6", "Temperature advice (guards)",
            "Read a temperature (int). Using <code>match</code> with guards: "
            "below 0 &rarr; <code>Freezing</code>, 0&ndash;15 &rarr; <code>Cold</code>, "
            "16&ndash;30 &rarr; <code>Warm</code>, above 30 &rarr; <code>Hot</code>.",
            """# 1. Read temp as an int
# 2. Match temp using guards like: case t if t < 0:
""",
            [
                case(["-4"], "Freezing"),
                case(["10"], "Cold"),
                case(["22"], "Warm"),
                case(["35"], "Hot"),
            ],
            hint="Order the guards from lowest to highest: < 0, <= 15, <= 30, then case _:",
            level="Challenge",
        ),
        exercise(
            "mat-7", "Coordinate locator",
            "Read <code>x</code> and <code>y</code> (ints). Match the tuple <code>(x, y)</code> and print: "
            "<code>Origin</code>, <code>X-axis</code>, <code>Y-axis</code>, or "
            "<code>Quadrant 1</code> / <code>Quadrant 2</code> / <code>Quadrant 3</code> / <code>Quadrant 4</code>.",
            """# 1. Read x and y as whole numbers
# 2. match (x, y):
#      handle (0, 0), (_, 0), (0, _) first
#      then use guards for the 4 quadrants
""",
            [
                case(["0", "0"], "Origin"),
                case(["5", "0"], "X-axis"),
                case(["0", "-3"], "Y-axis"),
                case(["2", "4"], "Quadrant 1"),
                case(["-2", "4"], "Quadrant 2"),
                case(["-2", "-4"], "Quadrant 3"),
                case(["2", "-4"], "Quadrant 4"),
            ],
            hint="Use case (x, y) if x > 0 and y > 0: for Quadrant 1, and so on.",
            level="Challenge",
        ),
    ],
}


# ----- Lesson 4: For loops ---------------------------------------------------

FOR_LOOPS = {
    "slug": "for-loops",
    "title": "For loops",
    "blurb": "Repeat code for every item in a sequence or range.",
    "body": (
        """
        <p>A <code>for</code> loop repeats a block of code once for each item in a sequence &mdash;
        such as a range of numbers, the letters of a string, or the items of a list.
        Use it whenever you <b>know how many times</b> to repeat, or when you already have a collection to walk through.</p>
        <pre>for item in sequence:
    # this indented code runs once per item</pre>
        <p><code>item</code> is the <b>loop variable</b>. On each round it automatically holds the next value from the sequence.
        When the sequence ends, Python moves on to the first unindented line after the loop.</p>
        """
        + example(
            "range(): counting with numbers",
            "<code>range(stop)</code> counts from 0 up to, <b>but not including</b>, stop. "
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
            "To include <code>n</code> when counting from 1, always write <code>range(1, n + 1)</code>.",
        )
        + example(
            "Looping over strings and lists",
            "A string is a sequence of characters and a list is a sequence of items, "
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
            "Create a tracking variable <b>before</b> the loop, then update it inside the loop. "
            "<code>total += n</code> is shorthand for <code>total = total + n</code>. "
            "This pattern powers sums, counts, averages, products, and building new strings.",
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
        + topic(
            "Dry-run trace table (accumulator)",
            "<p>Tracing variables on paper is the fastest way to understand any loop. "
            "Here is every round of the loop above:</p>"
            + table(
                ["Round", "<code>n</code>", "<code>total</code> (after)", "<code>n &gt; 10</code>?", "<code>count</code> (after)"],
                [
                    ["Before", "&mdash;", "<code>0</code>", "&mdash;", "<code>0</code>"],
                    ["1", "<code>4</code>", "<code>4</code>", "False", "<code>0</code>"],
                    ["2", "<code>8</code>", "<code>12</code>", "False", "<code>0</code>"],
                    ["3", "<code>15</code>", "<code>27</code>", "True", "<code>1</code>"],
                    ["4", "<code>16</code>", "<code>43</code>", "True", "<code>2</code>"],
                ],
            )
            + callout(
                "tip",
                "Check where you print!",
                "Printing <b>inside</b> the loop shows every intermediate step. "
                "Printing <b>after</b> (unindented) shows only the final result.",
            ),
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
            "Pairing sequences with zip and reversed",
            "<code>zip()</code> walks through two sequences side by side, stopping at the shorter one. "
            "<code>reversed()</code> walks backward without modifying the original.",
            """
names = ["Asha", "Ravi"]
scores = [92, 85]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

for n in reversed(range(1, 4)):
    print(n)
            """,
            """
Asha: 92
Ravi: 85
3
2
1
            """,
        )
        + example(
            "break and continue",
            "<code>continue</code> skips the rest of the current round and jumps to the next item. "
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
            "Loops inside loops (nested loops)",
            "A loop inside another loop runs completely for every single round of the outer loop. "
            "Think of a clock: the minute hand finishes a full circle for each hour.",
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
        + topic(
            "Common for-loop mistakes",
            callout(
                "warn",
                "Watch out for these 3 bugs",
                "<b>1. Off-by-one error:</b> <code>range(1, 5)</code> stops at <code>4</code>, not <code>5</code>. Use <code>range(1, 6)</code> to include <code>5</code>.<br>"
                "<b>2. Resetting the accumulator inside the loop:</b> putting <code>total = 0</code> inside <code>for</code> wipes it every round!<br>"
                "<b>3. Indenting the final <code>print()</code>:</b> if it sits inside the loop, you will print partial totals on every step.",
            ),
        )
        + recap([
            "Use <code>for item in sequence:</code> when you have a collection or a known count.",
            "Remember <code>range(start, stop)</code> excludes <code>stop</code> &mdash; use <code>n + 1</code> to include <code>n</code>.",
            "Initialize accumulators (<code>total = 0</code>, <code>result = \"\"</code>, <code>fact = 1</code>) <b>before</b> the loop.",
            "Use <code>enumerate()</code> for indexes, <code>zip()</code> for parallel sequences, and <code>break</code>/<code>continue</code> for flow control.",
            "When stuck, build a dry-run trace table showing each variable per round.",
        ])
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
            hint="Use for i in range(1, n + 1):",
            level="Starter",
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
            hint="Make sure print(total) is NOT indented inside the loop.",
            level="Starter",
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
            hint='print(f"{n} x {i} = {n * i}") inside range(1, 11).',
            level="Core",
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
            hint='for ch in word: and check if ch in "aeiou":',
            level="Core",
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
            hint='print("*" * row) inside for row in range(1, n + 1):',
            level="Core",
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
            hint="Even better habit: initialize largest from the first number, or follow the comment using -1 for positive inputs.",
            level="Core",
        ),
        exercise(
            "for-7", "Factorial",
            "Read a non-negative whole number <code>n</code> and print <code>n!</code> (for example, <code>5! = 1 * 2 * 3 * 4 * 5 = 120</code>, and <code>0! = 1</code>).",
            """# 1. Read n as a whole number
# 2. Create a variable called result and set it to 1 (not 0!)
# 3. Loop i from 1 to n and multiply result by i
# 4. Print result
""",
            [case(["5"], "120"), case(["1"], "1"), case(["0"], "1"), case(["6"], "720")],
            hint="Start result = 1 so multiplying does not turn everything into 0 (and 0! naturally stays 1).",
            level="Core",
        ),
        exercise(
            "for-8", "Sum of even numbers",
            "Read <code>n</code> and print the sum of all even numbers from 1 to <code>n</code> (inclusive).",
            """# 1. Read n as a whole number
# 2. Loop through even numbers from 2 up to n (or check i % 2 == 0)
# 3. Add them to total and print total
""",
            [case(["10"], "30"), case(["5"], "6"), case(["1"], "0")],
            hint="range(2, n + 1, 2) steps directly over 2, 4, 6, ...",
            level="Core",
        ),
        exercise(
            "for-9", "FizzBuzz",
            "Read <code>n</code>. For each number from 1 to <code>n</code>: print <code>FizzBuzz</code> if divisible by both 3 and 5, "
            "<code>Fizz</code> if divisible by 3, <code>Buzz</code> if divisible by 5, otherwise the number itself.",
            """# 1. Read n as a whole number
# 2. Loop i from 1 to n
# 3. Check divisibility by 3 AND 5 FIRST!
""",
            [
                case(["5"], "1\n2\nFizz\n4\nBuzz"),
                case(["15"], "1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz"),
            ],
            hint="Check i % 15 == 0 (or i % 3 == 0 and i % 5 == 0) before checking 3 or 5 separately.",
            level="Challenge",
        ),
        exercise(
            "for-10", "Reverse a word",
            "Build the reversed word using a <code>for</code> loop (do not use slicing <code>[::-1]</code>).",
            """# 1. Read a word
# 2. Start rev = ""
# 3. Loop through each letter in word and put it IN FRONT of rev:
#      rev = letter + rev
# 4. Print rev
""",
            [case(["python"], "nohtyp"), case(["level"], "level"), case(["a"], "a")],
            hint="Order matters: letter + rev prepends; rev + letter just copies the word.",
            level="Challenge",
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
        <p>A <code>while</code> loop repeats its block <b>as long as</b> a condition stays true.
        Use it when you do <b>not</b> know in advance how many rounds you need (for example,
        waiting for valid input, doubling until a target, or peeling off digits of a number).</p>
        <p>Every healthy <code>while</code> loop has three parts:</p>
        <pre>count = 1               # 1. set up (initial state)
while count &lt;= 3:      # 2. condition (checked before every round)
    print(count)
    count += 1          # 3. update (moves condition toward False)</pre>
        """
        + callout(
            "warn",
            "Infinite loop warning",
            "If part 3 (the update) is missing or moves in the wrong direction, the condition never becomes "
            "<code>False</code> and the loop runs forever. In the browser, refresh the page to stop it.",
        )
        + example(
            "A basic while loop",
            "The condition is checked <b>before</b> each round. When it becomes false, "
            "Python exits the loop and runs the next unindented line.",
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
            "How many times must you double 100 before passing 1000? "
            "You do not need logarithms &mdash; let the loop count for you.",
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
            "A special stop value that ends a loop is called a <b>sentinel</b>. "
            "Read once before the loop, then read again at the <b>end</b> of every round. "
            "If the user types <code>5</code>, <code>8</code>, <code>2</code>, and then <code>-1</code>:",
            """
total = 0
number = int(input())
while number >= 0:
    total += number
    number = int(input())
print(total)
            """,
            "15",
            "Because we read again at the bottom, the sentinel <code>-1</code> stops the loop without being added to <code>total</code>.",
        )
        + example(
            "while True with break and continue",
            "<code>while True</code> loops until a <code>break</code> runs. "
            "<code>continue</code> skips straight to the next round. "
            "Always update your counter <b>before</b> <code>continue</code>, or the loop can get stuck forever.",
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
            "<code>n % 10</code> peels off the last digit and <code>n // 10</code> removes it. "
            "Repeating both steps until <code>n == 0</code> visits every digit from right to left.",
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
        + topic(
            "Dry-run trace table (digit loop)",
            "<p>Watch how <code>n</code> shrinks on every round for <code>n = 4821</code>:</p>"
            + table(
                ["Round", "<code>n</code> (start)", "<code>n % 10</code>", "<code>total</code> (after)", "<code>n // 10</code>", "<code>digits</code>"],
                [
                    ["1", "<code>4821</code>", "<code>1</code>", "<code>1</code>", "<code>482</code>", "<code>1</code>"],
                    ["2", "<code>482</code>", "<code>2</code>", "<code>3</code>", "<code>48</code>", "<code>2</code>"],
                    ["3", "<code>48</code>", "<code>8</code>", "<code>11</code>", "<code>4</code>", "<code>3</code>"],
                    ["4", "<code>4</code>", "<code>4</code>", "<code>15</code>", "<code>0</code>", "<code>4</code>"],
                ],
            )
            + "<p>Now <code>n &gt; 0</code> is <code>False</code>, so the loop stops with <code>digits = 4</code> and <code>total = 15</code>.</p>",
        )
        + example(
            "Input validation loop",
            "<code>while</code> is ideal for rejecting invalid user input until a valid value arrives. "
            "Suppose the user types <code>-5</code>, <code>150</code>, then <code>82</code>:",
            """
score = int(input())
while score < 0 or score > 100:
    print("Invalid, try again")
    score = int(input())
print("Accepted:", score)
            """,
            """
Invalid, try again
Invalid, try again
Accepted: 82
            """,
        )
        + topic(
            "while vs for + infinite-loop checklist",
            table(
                ["Question", "Use <code>for</code>", "Use <code>while</code>"],
                [
                    ["Repeat a known number of times?", "Yes (<code>range(n)</code>)", "Possible, more verbose"],
                    ["Walk every item of a string/list?", "Yes (cleanest)", "Needs manual index"],
                    ["Stop when user types a sentinel?", "No", "Yes"],
                    ["Stop when a calculation reaches a goal?", "No", "Yes"],
                ],
            )
            + callout(
                "tip",
                "3-second safety check before running a while loop",
                "<b>1.</b> Is the condition variable initialized before the loop?<br>"
                "<b>2.</b> Is it guaranteed to change on <em>every</em> path (including before <code>continue</code>)?<br>"
                "<b>3.</b> Does it handle edge cases like <code>n = 0</code>?",
            ),
        )
        + recap([
            "Every <code>while</code> loop needs 3 parts: setup, condition, and update.",
            "Use sentinel loops when stopping depends on input (like <code>\"quit\"</code> or <code>-1</code>).",
            "Always update variables <b>before</b> <code>continue</code> inside a <code>while</code> loop.",
            "Digit peeling uses <code>n % 10</code> (last digit) and <code>n = n // 10</code> (drop last digit).",
            "Prefer <code>for</code> when the count or sequence is known; use <code>while</code> when waiting for a condition.",
        ])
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
            hint="Use n -= 1 inside the loop and print('Liftoff!') outside.",
            level="Starter",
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
            hint='Condition: while word != "quit": — remember to read word again inside the loop!',
            level="Starter",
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
            hint="Inside while n > 0:, do total += n % 10 and n //= 10.",
            level="Core",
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
            hint='Print with an f-string after the loop: f"Access granted on attempt {attempts}".',
            level="Core",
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
            hint="Use while value < target: value *= 2.",
            level="Core",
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
            hint="reversed_n = reversed_n * 10 + (n % 10), then n //= 10.",
            level="Core",
        ),
        exercise(
            "whi-7", "Count digits",
            "Read a non-negative whole number <code>n</code> and count how many digits it has. "
            "Watch out for the edge case <code>n = 0</code> (it has <code>1</code> digit!).",
            """# 1. Read n as a whole number
# 2. Handle n == 0 (print 1)
# 3. Otherwise, count how many times you can divide n by 10 until n becomes 0
""",
            [case(["4821"], "4"), case(["7"], "1"), case(["0"], "1"), case(["100000"], "6")],
            hint="If n == 0: digits = 1 else loop while n > 0: n //= 10; digits += 1.",
            level="Core",
        ),
        exercise(
            "whi-8", "Collatz steps",
            "Start with a positive whole number <code>n</code>. While <code>n != 1</code>: "
            "if <code>n</code> is even, divide by 2 (<code>n //= 2</code>); if odd, replace with <code>3 * n + 1</code>. "
            "Count and print how many steps it takes to reach <code>1</code>.",
            """# 1. Read n as a whole number
# 2. Set steps = 0
# 3. While n != 1: apply the even/odd rule and add 1 to steps
# 4. Print steps
""",
            [case(["1"], "0"), case(["6"], "8"), case(["27"], "111")],
            hint="Remember to use integer division // 2 so n stays an int.",
            level="Challenge",
        ),
        exercise(
            "whi-9", "Palindrome number",
            "A number is a palindrome if it reads the same forward and backward (like <code>121</code>). "
            "Do not convert to a string. Print <code>Palindrome</code> or <code>Not a palindrome</code>.",
            """# 1. Read n as a whole number
# 2. Save original = n before the loop changes n!
# 3. Reverse n using a while loop (same as Reverse a number)
# 4. Compare reversed_n == original
""",
            [
                case(["121"], "Palindrome"),
                case(["1234"], "Not a palindrome"),
                case(["0"], "Palindrome"),
                case(["1221"], "Palindrome"),
            ],
            hint="Saving original = n before modifying n in the while loop is the key step.",
            level="Challenge",
        ),
    ],
}


# ----- Lesson 6: Functions ---------------------------------------------------

FUNCTIONS = {
    "slug": "functions",
    "title": "Functions (def)",
    "blurb": "Package reusable logic with parameters, return values, and scope.",
    "body": (
        """
        <p>A <b>function</b> is a named block of reusable code. You define it once with
        <code>def</code>, pass inputs through <b>parameters</b>, and send a result back with
        <code>return</code>.</p>
        <pre>def function_name(parameter1, parameter2):
    \"\"\"Optional docstring describing what the function does.\"\"\"
    # indented body runs only when called
    return result</pre>
        <p>Follow the 4-step execution flow when Python sees a function call:</p>
        <ol>
          <li><b>Jump</b> to the function definition and bind arguments to parameters.</li>
          <li><b>Execute</b> the indented body line by line.</li>
          <li><b>Return</b> the result back to the exact spot where it was called (or <code>None</code> if there is no <code>return</code>).</li>
          <li><b>Resume</b> running the rest of your program.</li>
        </ol>
        """
        + example(
            "Defining and calling",
            "Defining a function does <em>not</em> run it. Its body only runs each time you call it with parentheses <code>()</code>.",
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
            "Parameters and arguments",
            "A <b>parameter</b> is the variable name in the <code>def</code> line. "
            "An <b>argument</b> is the actual value you pass in when calling the function.",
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
            "<code>return</code> hands a value back to the caller so you can store it, test it, or use it in more maths. "
            "<code>print()</code> only displays text on screen and leaves the function returning <code>None</code>.",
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
            "Rule of thumb: <b>return</b> values from helper functions so they stay reusable; <b>print</b> at the edges of your program.",
        )
        + example(
            "Default values and keyword arguments",
            "A default value is used when the caller omits that argument. "
            "Keyword arguments let you pass values by name in any order.",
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
            "Multiple return values (unpacking)",
            "Separate values with a comma after <code>return</code> to send back more than one result as a tuple, "
            "then unpack them directly into variables.",
            """
def min_max(numbers):
    return min(numbers), max(numbers)

lo, hi = min_max([8, 2, 15, 4])
print(lo)
print(hi)
            """,
            """
2
15
            """,
        )
        + example(
            "Composing functions together",
            "Small functions that each do <b>one clear job</b> can call each other like building blocks. "
            "<code>return</code> also exits a function immediately &mdash; an early return often removes extra <code>else</code> nesting.",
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
            "A variable created inside a function is <b>local</b>: it exists only while that function runs "
            "and does not overwrite an outer variable with the same name.",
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
            "Pass data into functions via parameters and get data out via <code>return</code> instead of relying on global variables.",
        )
        + topic(
            "Common function mistakes",
            callout(
                "warn",
                "Check these when a function misbehaves",
                "<b>1. Printing instead of returning:</b> automated tests inspect the returned value, so if you see <code>None</code>, you probably forgot <code>return</code>.<br>"
                "<b>2. Writing <code>return</code> inside a loop too early:</b> the very first <code>return</code> stops the whole function immediately!<br>"
                "<b>3. Forgetting parentheses when calling:</b> <code>greet</code> refers to the function itself; <code>greet()</code> runs it.<br>"
                "<b>4. Calling a function before defining it:</b> Python reads top to bottom, so <code>def</code> must come before the call.",
            ),
        )
        + recap([
            "Define reusable blocks with <code>def name(params):</code> and end with <code>return value</code>.",
            "Prefer <code>return</code> over <code>print()</code> inside functions so callers can reuse the result.",
            "Give optional parameters default values (always after required parameters).",
            "Variables defined inside a function are local &mdash; pass inputs in as parameters and send results out with <code>return</code>.",
            "Break bigger problems into small functions that call each other.",
        ])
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
            hint="def add(a, b):\n    return a + b",
            level="Starter",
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
            hint="You can return the comparison directly: return n % 2 == 0",
            level="Starter",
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
            hint='def greet(name, greeting="Hello"):\n    return f"{greeting}, {name}!"',
            level="Core",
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
            hint="Update best with two separate if statements (not elif) so both b and c are checked.",
            level="Core",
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
            hint="Make sure return count is unindented to the function body level, outside the loop.",
            level="Core",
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
            hint="Only return True AFTER the loop finishes without finding any divisor.",
            level="Core",
        ),
        exercise(
            "def-7", "Celsius to Fahrenheit",
            "Define <code>to_fahrenheit(c)</code> that returns <code>round(c * 9 / 5 + 32, 1)</code>.",
            """# 1. Define to_fahrenheit(c)
# 2. Return c * 9 / 5 + 32 rounded to 1 decimal place
""",
            [
                case([], "32.0", call="print(to_fahrenheit(0))"),
                case([], "212.0", call="print(to_fahrenheit(100))"),
                case([], "98.6", call="print(to_fahrenheit(37))"),
            ],
            hint="Use round(c * 9 / 5 + 32, 1).",
            level="Core",
        ),
        exercise(
            "def-8", "Factorial function",
            "Define <code>factorial(n)</code> that returns <code>n!</code> for any non-negative integer <code>n</code>.",
            """# 1. Define factorial(n)
# 2. Compute the product of numbers from 1 to n (0! is 1)
# 3. Return the result
""",
            [
                case([], "1 1 120", call="print(factorial(0), factorial(1), factorial(5))"),
                case([], "720", call="print(factorial(6))"),
            ],
            hint="Start result = 1 and loop for i in range(1, n + 1): result *= i.",
            level="Core",
        ),
        exercise(
            "def-9", "Palindrome checker",
            "Define <code>is_palindrome(text)</code> that returns <code>True</code> if <code>text</code> reads the same "
            "forward and backward, ignoring letter case (e.g. <code>\"Madam\"</code> &rarr; <code>True</code>).",
            """# 1. Define is_palindrome(text)
# 2. Lowercase text with text.lower()
# 3. Compare it with its reversed version and return the bool
""",
            [
                case([], "True False True", call='print(is_palindrome("Madam"), is_palindrome("Python"), is_palindrome("racecar"))'),
                case([], "True", call='print(is_palindrome("a"))'),
            ],
            hint="cleaned = text.lower(), then return cleaned == cleaned[::-1].",
            level="Challenge",
        ),
        exercise(
            "def-10", "Count primes (composition)",
            "Write <b>two</b> functions: <code>is_prime(n)</code> and <code>count_primes(limit)</code>. "
            "<code>count_primes(limit)</code> should call <code>is_prime</code> to count how many prime numbers "
            "exist from 1 to <code>limit</code> (inclusive).",
            """# 1. Define is_prime(n)
# 2. Define count_primes(limit) that loops i from 2 to limit
#    and adds 1 to count whenever is_prime(i) is True
# 3. Return count
""",
            [
                case([], "4", call="print(count_primes(10))"),
                case([], "8", call="print(count_primes(20))"),
                case([], "0", call="print(count_primes(1))"),
            ],
            hint="Reuse your is_prime function from earlier inside count_primes!",
            level="Challenge",
        ),
    ],
}

# ---------------------------------------------------------------------------
# 3. Lesson order (this is the order shown on the site)
# ---------------------------------------------------------------------------

LESSONS = [VARIABLES, IF_ELSE, MATCH_CASE, FOR_LOOPS, WHILE_LOOPS, FUNCTIONS]

BY_SLUG = {lesson["slug"]: lesson for lesson in LESSONS}
ALL_IDS = {ex["id"] for lesson in LESSONS for ex in lesson["exercises"]}

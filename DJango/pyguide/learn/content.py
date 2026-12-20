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
4
Ninjazz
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
    "blurb": "Repeat something a known number of times.",
    "body": """
        <p>A <code>for</code> loop walks through a sequence.
        <code>range(1, 4)</code> gives 1, 2, 3 (the end is not included).</p>
        <pre>for i in range(1, 4):
    print(i)

total = 0
for x in [5, 10, 15]:
    total = total + x
print(total)</pre>
        <p>The second loop shows a common pattern: start a total at 0,
        then add to it each time around.</p>
    """,
    "exercises": [
        exercise(
            "for-1", "Count up",
            "Read <code>n</code>. Print the numbers from 1 to n, one per line.",
            "n = int(input())\n",
            [case(["3"], "1\n2\n3"), case(["5"], "1\n2\n3\n4\n5")],
        ),
        exercise(
            "for-2", "Add them up",
            "Read <code>n</code>. Print the sum of 1 to n.",
            "n = int(input())\ntotal = 0\n# loop from 1 to n and add each number to total\n\nprint(total)\n",
            [case(["5"], "15"), case(["10"], "55"), case(["1"], "1")],
        ),
    ],
}


# ----- Lesson 5: While loops -------------------------------------------------

WHILE_LOOPS = {
    "slug": "while-loops",
    "title": "While loops",
    "blurb": "Repeat until something changes.",
    "body": """
        <p>A <code>while</code> loop repeats as long as its condition is true.
        Something inside the loop must change, or it never stops.</p>
        <pre>count = 3
while count &gt; 0:
    print(count)
    count = count - 1</pre>
        <p>Use <code>while True:</code> with <code>break</code> to stop from inside the loop.</p>
    """,
    "exercises": [
        exercise(
            "whi-1", "Countdown",
            "Read <code>n</code>. Count down from n to 1, one per line, "
            "then print <code>Liftoff!</code>",
            "n = int(input())\n",
            [case(["3"], "3\n2\n1\nLiftoff!"), case(["1"], "1\nLiftoff!")],
        ),
        exercise(
            "whi-2", "Count until quit",
            "Keep reading words until the word <code>quit</code> is entered. "
            "Then print how many words came before it.",
            "count = 0\n",
            [
                case(["a", "b", "quit"], "2"),
                case(["quit"], "0"),
                case(["x", "y", "z", "quit"], "3"),
            ],
        ),
    ],
}


# ----- Lesson 6: Functions ---------------------------------------------------

FUNCTIONS = {
    "slug": "functions",
    "title": "Functions (def)",
    "blurb": "Package code you can reuse.",
    "body": """
        <p>A function is a named block of code. <code>def</code> creates it,
        parameters take input, and <code>return</code> sends a value back.</p>
        <pre>def square(n):
    return n * n

print(square(4))</pre>
        <p><code>print</code> shows something on screen. <code>return</code> hands a value
        back to the code that called the function. Most functions should return.</p>
    """,
    "exercises": [
        exercise(
            "def-1", "Add two numbers",
            "Write <code>add(a, b)</code> that returns the sum of a and b.",
            "def add(a, b):\n    # return the sum\n    pass\n",
            [
                case([], "5", call="print(add(2, 3))"),
                case([], "0", call="print(add(-1, 1))"),
            ],
        ),
        exercise(
            "def-2", "Even or odd",
            "Write <code>is_even(n)</code> that returns <code>True</code> if n is even, "
            "otherwise <code>False</code>.",
            "def is_even(n):\n    pass\n",
            [
                case([], "True False", call="print(is_even(4), is_even(7))"),
                case([], "True", call="print(is_even(0))"),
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

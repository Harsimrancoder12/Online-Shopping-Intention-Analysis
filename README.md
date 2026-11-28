Training Diary 2026
Day 1
Date: 22 June 2026
Introduction to Python
On the first day of the AI/ML training program, we installed Python and learned about different platforms for writing and executing Python code. We were introduced to Google Colab, a cloud-based environment that allows users to write and run Python programs directly through a web browser without installing software locally.

Learning Objectives
By the end of this session, you will understand:

Variables: What they are and how Python handles them in memory (the "reference" model).
Data Types: The built-in data types in Python (int, float, complex, str, list, tuple, dict, set, bool, None).
Mutability vs. Immutability: Why this distinction is critical for data science.
Type Casting: How to convert between different data types.
Best Practices: Variable naming conventions in Python.
Write a python program that takes a student's name and marks as input and prints a formatted result card showing Pass/Fail.
Example 1 Example 2
1. Variables: Pointers to Memory
In many programming languages (like C or Java), a variable is seen as a labeled box that holds a value. In Python, however, a variable is a nametag (reference) attached to an object in memory.

When you write:

x = 42
Python does three things:

Creates an integer object with the value 42 in memory.
Creates a variable name x.
Binds (links) the name x to the memory address of the object 42.
We can inspect the memory address using the id() function, and check the type of the object using type().
Variable image 1

1.1 Sharing References
When you assign one variable to another, e.g., y = x, Python does not copy the value. Instead, it makes y point to the same object that x is pointing to.
Reference image

1.2 Dynamic Typing
Python is dynamically typed, meaning you do not need to declare the variable type beforehand. The type is associated with the object, not the variable name. A variable name can point to an integer at one point and a string at another.
Dynamic typing

2. Core Built-in Data Types
Python has several standard data types built-in. Let's look at them grouped by category.

2.1 Numeric Types
int: Integers (positive, negative, zero, of unlimited precision).
float: Decimal numbers (IEEE 754 double precision floating-point).
complex: Complex numbers written as real + imag j.
numeric
2.2 Text / String Type
str: Strings in Python are Unicode-compliant characters enclosed in single ', double ", or triple ''' or """ quotes (useful for multi-line strings).
string
2.3 Boolean & None Types
bool: Logical values True or False. Used extensively in conditions and loops.
NoneType: Represented by the keyword None. Indicates the absence of a value or a null value (similar to null in Java/C++).
Boolean type
3. Mutability vs. Immutability
This is one of the most important concepts to master in Python.

Immutable Objects: Once created, their value cannot be changed in place.
Examples: int, float, str, tuple, bool, frozenset.
Mutable Objects: Their value can be changed in place without changing their identity (memory address).
Examples: list, dict, set.
3.1 Immutable Behavior (e.g., Integer)
Let's modify an integer and observe its memory address before and after.
immutable

3.2 Mutable Behavior (e.g., List)
Let's modify a list and observe its memory address.
image

3.3 The Danger of Mutable References
Because mutable objects can be modified in-place, having multiple variables reference the same mutable object can lead to unexpected bugs.
Danger of mutable 

3.4 How to Avoid Mutable Reference Bugs
If you want to copy a mutable object without referencing the same one, you need to create a copy of it.
Avoid bug errors

4. Sequence & Collection Types
Let's briefly introduce Python's main collection types which are heavily used in AI/ML data preprocessing:

List (list): Ordered, mutable, allows duplicate elements.
Tuple (tuple): Ordered, immutable, allows duplicate elements. Think of it as a read-only list.
Dictionary (dict): Unordered (ordered by insertion in Python 3.7+), mutable, key-value pairs, keys must be unique and immutable.
Set (set): Unordered, mutable, unique elements only.
image  collections
5. Type Casting / Conversion
Type casting is the process of converting a variable from one data type to another.

Implicit Type Conversion: Done automatically by Python interpreter (e.g., adding an int and a float yields a float).
Explicit Type Conversion: Done manually using Python constructor functions like int(), float(), str(), list(), tuple(), set(), etc.
implicit and explicit
Operators in Python
Operators are symbols used to perform operations on values and variables.

1. Arithmetic Operators
Used to perform mathematical calculations.

Operator	Description	Example
+	Addition	5 + 2 = 7
-	Subtraction	5 - 2 = 3
*	Multiplication	5 * 2 = 10
/	Division	5 / 2 = 2.5
%	Modulus (Remainder)	5 % 2 = 1
//	Floor Division	5 // 2 = 2
**	Exponentiation	5 ** 2 = 25
Arithmetic operators
2. Comparison Operators
Used to compare two values and return True or False.

Operator	Meaning
==	Equal to
!=	Not equal to
>	Greater than
<	Less than
>=	Greater than or equal to
<=	Less than or equal to
comparison
3. Logical Operators
Used to combine conditional statements.

Operator	Description
and	Returns True if both conditions are True
or	Returns True if at least one condition is True
not	Reverses the result
logical
4. Assignment Operators
Used to assign and update values in variables.

Operator	Example
+=	x += 5
-=	x -= 5
*=	x *= 5
/=	x /= 5
//=	x //= 5
**=	x **= 5
Assignment operators
Day 2
23 June 2026
5. Bitwise Operators
Bitwise operators are used to compare (binary) numbers:

Operator	Name	Description	Example
&	AND	Sets each bit to 1 if both bits are 1	x & y
|	OR	Sets each bit to 1 if one of two bits is 1	x | y
^	XOR	Sets each bit to 1 if only one of two bits is 1	x ^ y
~	NOT	Inverts all the bits	~x
<<	Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off	x << 2
>>	Signed right shift	Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off	x >> 2
bitwise
6. Membership operator
Membership operators are used to test if a sequence is presented in an object:

Operator	Description	Example
in	Returns True if a sequence with the specified value is present in the object	x in y
not in	Returns True if a sequence with the specified value is not present in the object	x not in y
Membership
7. Identity operator
Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location:

Operator	Description	Example
is	Returns True if both variables are the same object	x is y
is not	Returns True if both variables are not the same object	x is not y
Identity
Python Loops: for and while
Loops allow us to repeat a block of code multiple times. In Python, there are two native loops: for and while.

1 The for Loop and range()
The for loop is iterator-based. It traverses a sequence (list, tuple, string, set, dictionary) or an iterator.
We use range(start, stop, step) to generate a sequence of numbers:

start (optional): Defaults to 0.
stop (required): Generates numbers up to, but not including, this value.
step (optional): Step value for incrementing (or decrementing).
for loop 1 iterating over a list password example for loop
2 The while Loop
A while loop continues executing a block of code as long as a specified condition is True.

Warning: You must ensure that the condition is updated inside the loop to eventually evaluate to False, otherwise you will create an infinite loop.
while loop 1

3 How to Use Loops (Practical Iteration & Controls)
A. Loop Control Statements:
Python provides control statements to modify the execution flow of loops:

1. The break Statement
The break statement terminates the loop immediately when triggered, jumping to the code execution directly after the loop.
image

2. The continue Statement
The continue statement skips the rest of the current loop iteration and moves directly to the next iteration.
continue

3. The pass Statement
The pass statement is a null operation. It does nothing and acts as a placeholder when the syntax requires a statement, but no action is needed yet.
pass statement

B. The Unique Loop else Clause:
In Python, loops can have an optional else block. The else block executes only if the loop terminates normally (i.e., completes all iterations without hitting a break statement). If a break is triggered, the else block is skipped.
Loop else

Control Flow Statements in Python
Control flow allows programs to make decisions and execute different blocks of code dynamically.

Syntax of Conditional Branching (if, elif, else)
if condition1:
    # executes if condition1 is True
elif condition2:
    # executes if condition1 is False and condition2 is True
else:
    # executes if all previous conditions are False
Exercise : Control Flow Branching
Write a script that classifies a person's age into the following categories:

age < 13: "Child"
age between 13 and 19 (inclusive): "Teenager"
age between 20 and 59 (inclusive): "Adult"
age >= 60: "Senior"
control flow branching
Day 3
24 June 2026
Python Foundations — Functions and Modular Programming
Functions—the building blocks of reusable and modular code. In AI/ML, functions are used everywhere: from defining custom data preprocessing pipelines, wrapping evaluation metrics, designing neural network layers, to structuring experiment run loggers.

Learning Objectives
Built-in Functions: Explore and apply standard Python helper functions (len, sum, max, min, abs, round).
Custom Functions: How to define and call your own functions using the def keyword.
Parameters vs. Arguments: Passing information into functions.
The return Statement: Getting results back from functions to use in other calculations.
Types of Arguments: Positional, keyword, default parameters, and variable-length arguments (*args, **kwargs).
Variable Scope: Understanding local vs. global variables and the global keyword.
Recursive Functions: Functions that call themselves (e.g., Factorial, Fibonacci).
1. Built-in (Inbuilt) Functions in Python
Python has several functions that are already created and ready to use. These are called built-in functions. In AI/ML, we use them constantly to get basic statistics of our dataset, inspect list lengths, or round float metrics.

Commonly used built-in functions:

len(sequence): Returns the number of items in a list, tuple, set, string, etc.
sum(iterable): Adds up all elements of a numerical collection.
max(iterable) / min(iterable): Returns the largest or smallest element.
abs(number): Returns the absolute (positive) value of a number (important for calculating absolute errors).
round(number, digits): Rounds a floating-point number to a specified number of decimal places.
print(...): Outputs text or values to the screen.
bulit in functions
2. Creating Custom Functions
While built-in functions are great, most of the time we need to write custom logic. In Python, we define a function using the def keyword, followed by the function name, parentheses (), and a colon :. The code inside the function must be indented.

2.1 Defining and Calling a Simple Function
A function does not run when you define it; it only runs when you explicitly call (execute) it by writing its name followed by parentheses.
custom function

2.2 Parameters and Arguments
Functions are much more useful when we can pass data into them. We do this by defining parameters (variable placeholders) inside the parentheses. When calling the function, we pass the actual values (arguments) into it.

Parameter: The variable listed in the function definition (e.g., username).
Argument: The actual value sent to the function when it is called (e.g., `"Amit"
function 1
3. The return Statement
In the previous exercise, your function printed the sum on the screen. However, printing is only for humans to see. In a program, we usually need the function to return the calculated value back so we can save it in a variable and use it in other calculations.

We use the return keyword to send a value back to the caller.

[gradient-alert] A function exits immediately when it hits a return statement. Any lines of code written after return inside the same function scope are unreachable and will not execute. return statement

Day 4
25 June 2026
4. Types of Arguments
Python is highly flexible in how parameters are passed to functions. Let's look at the primary ways:

4.1 Positional vs. Keyword Arguments
Positional Arguments: Assigned based on the order they are passed.
Keyword Arguments: Passed with name-value pairs (e.g., parameter=value), allowing you to pass them in any order.
4.2 Default Arguments
You can assign a default value to a parameter in the function definition. If the caller does not pass an argument for that parameter, the default is used.
various using arguments

4.3 Variable-Length Arguments (*args and **kwargs)
Sometimes, you don't know how many arguments will be passed to your function. Python provides two special symbols:

*args: Collects extra positional arguments into a Tuple.
**kwargs: Collects extra keyword arguments into a Dictionary.
args kwargs
5. Variable Scope: Local vs. Global
Variables are not accessible everywhere in a Python script. Where a variable is defined determines its scope:

Global Scope: Variables defined outside any function. They can be read anywhere in the file.
Local Scope: Variables defined inside a function. They can only be accessed inside that function. Once the function finishes running, local variables are destroyed.
global and local
The global Keyword
If you try to change a global variable inside a function, Python will normally create a new local variable with the same name. To modify the actual global variable, you must declare it using the global keyword.
global keyword

6. Recursive Functions
A recursive function is a function that calls itself to solve a problem. It works by breaking a complex problem down into smaller, simpler steps of the same problem.

Every recursive function must have two crucial parts:

Base Case: A simple condition that stops the recursion (prevents infinite loops!).
Recursive Case: The section where the function calls itself with a slightly simpler input.
6.1 Simple Example: Factorial
The factorial of a number 
n
 (written as 
n
!
) is the product of all positive integers less than or equal to 
n
. For example: 
5
!
=
5
×
4
×
3
×
2
×
1
=
120
. Formula: 
n
!
=
n
×
(
n
−
1
)
!
 with base case 
0
!
=
1
 and 
1
!
=
1
.
Recursive function

Python Foundations — Python Data Structures (Lists, Tuples, Dictionaries, and Sets)
Data Structures—the backbone of data storage, manipulation, and processing in Python. In AI/ML, these collections are absolutely crucial: from organizing features and training labels, to configuring hyperparameters, creating vocabularies, and filtering unique class labels.

Learning Objectives
Lists: Mutable ordered sequences, common methods, indexing/slicing, and how they represent features and labels.
Tuples: Immutable ordered sequences, memory/speed efficiency, packing/unpacking, and representing fixed dimensions (like image shapes).
Dictionaries: Key-value mappings (hash maps), keys hashability rule, safe lookups (.get()), and storing model configurations/evaluation metrics.
Sets: Unordered unique collections, set operations (union, intersection, difference), and handling class labels/vocabulary overlap in datasets.
Data Structures in Action: Side-by-side coding questions for immediate practice.
Comprehensive Practice: Complex questions at the end to integrate everything you've learned.
1. Lists: Mutable Sequences
A List in Python is an ordered, mutable sequence of items. It allows duplicates and can contain elements of different data types (though in AI/ML, we usually keep them homogeneous for tabular data).

1.1 Memory Representation & Mutability
Lists store references (pointers) to objects in memory rather than the actual values directly in a contiguous block.
Because lists are mutable, you can change, add, or remove elements in-place without changing the identity (id()) of the list itself.
1.2 Useful List Operations for AI/ML
Appending & Extending: .append(x) adds a single item, .extend(iterable) adds multiple items (e.g., merging batches).
Inserting & Removing: .insert(index, x), .remove(value) (removes first occurrence), and .pop(index) (removes and returns item).
Slicing: Extremely important for batching and sequence slicing: list[start:end:step].
Sorting: .sort() sorts in-place, whereas sorted(list) returns a new sorted list.
List types
Day 5
26 June 2026
2. Tuples: Locked-down Sequences
A Tuple is an ordered, immutable sequence of items. Once a tuple is created, its values cannot be altered, added, or deleted.

2.1 Why Use Tuples in AI/ML?
Data Safety: Prevents accidental modification of constant parameters (e.g., image_shape = (224, 224, 3)).
Performance: Tuples are faster to construct and use less memory than lists because they are allocated in a single, fixed-size memory block.
Dictionary Keys: Because tuples are immutable, they are hashable and can be used as dictionary keys (lists cannot).
2.2 Unpacking and Wildcards
We can extract elements of a tuple into individual variables directly (unpacking).
We can use the wildcard operator * to capture multiple elements into a list during unpacking.
Tuples
Wildcard Unpacking
Wildcard unpacking in Python tuples means using the * operator while unpacking a tuple to collect multiple values into a list.

Syntax
a, *b, c = tuple_name
a → gets the first element.
*b → gets all the middle elements as a list.
c → gets the last element.

Wildcard unpacking
Exercise: Dataset Split Unpacker (Tuples)
When training ML models, we split our dataset into train, validation, and test splits.

Write a function unpack_splits(split_tuple) that takes a nested tuple formatted as: ( (X_train, y_train), (X_val, y_val), (X_test, y_test) ).
The function should unpack these splits and print:
The size/length of X_train
The size/length of X_val
The size/length of X_test
Test your function with the provided dataset_splits variable.
Dataset S lit Unpacker tuple example
3. Dictionaries: Fast Key-Value Maps
A Dictionary in Python is an unordered (insertion-ordered since 3.7) collection of key-value pairs. Dictionaries use an underlying Hash Table, allowing key lookups in constant time (
O
(
1
)
 on average), which is incredibly fast!

3.1 Rules of Hashability
Keys MUST be immutable (hashable) objects (e.g., strings, numbers, tuples). You cannot use lists or dictionaries as keys.
Values can be anything, including lists, other dictionaries, or custom objects.
3.2 Key Methods
Accessing Safely: Using dict[key] raises a KeyError if the key doesn't exist. Using dict.get(key, default) returns the default value (or None) safely without crashing.
Iteration: Use .keys(), .values(), or .items() (which returns a view of key-value tuples).
Updating: dict[key] = value updates or inserts the key-value pair.
Dictionary
Counting Occurrences of List Elements Using Dictionary:
This program uses a dictionary to count how many times each element appears in a list. The count() method finds the number of occurrences of each element, and the dictionary stores the element as the key and its frequency as the value.

counting frequency using dictionary
4. Sets: Unique Collections
A Set is an unordered collection of unique elements. Like dictionaries, sets use hash tables under the hood, making membership tests (element in set) extremely fast ($O(1)$).

4.1 Set Operations
Sets are ideal for mathematical operations:

Union (| or .union()): Combined unique elements from both sets.
Intersection (& or .intersection()): Elements present in both sets.
Difference (- or .difference()): Elements in the first set but not the second.
Symmetric Difference (^ or .symmetric_difference()): Elements in either set, but not both.
Sets example
Example of Union, Intersection, Difference:
Example of Union, Intersection, Difference
Day 6
29 June 2026
NumPy Essentials for AI & Machine Learning
we transition from pure Python to NumPy (Numerical Python), the most important library for handling numbers, matrices, and datasets in AI.
In AI and Machine Learning, your data is always represented as grids of numbers (like rows of data, pixel values in images, or word frequencies in texts). While Python lists can store these numbers, they are very slow. NumPy introduces a special array structure that runs up to 100x faster than standard Python lists.

Learning Objectives
NumPy Arrays vs. Python Lists: Why NumPy is faster (Memory Layout).
Creating Arrays & Attributes: Creating 1D and 2D arrays, and checking .shape and .dtype.
Vectorization: Performing math operations on full datasets without writing slow for loops.
Slicing & Indexing: Extracting features (
X
) and labels (
y
) from a dataset.
Data Cleaning & Filtering: Using Boolean masks and np.where() to handle outliers or invalid data.
Statistical Summaries & Broadcasting: Calculating mean/standard deviation and standardizing data.
Reshaping & Flattening: Changing array structures for model inputs.
1. Introduction: Why NumPy Arrays?
Python Lists: Store pointers to values scattered across your computer's memory. This makes them flexible but slow for doing heavy calculations.
NumPy Arrays: Store numbers directly side-by-side in a contiguous block of memory of a single data type. This allows your CPU to perform operations on the numbers instantly.
Let's import numpy (usually as np) and create our first arrays:
numpy

numpy 1d array numpy 2d array
2. Vectorization: Math Without Loops
If you want to perform math on every item in a Python list, you must write a for loop. In NumPy, you can do math operations directly on the array. NumPy applies the operation to every element automatically. This is called vectorization.

vectorized
Speed Comparison: Python Loop vs. NumPy Vectorization
Let's see the speed difference by adding one million numbers together:

speed comparison
3. Indexing & Slicing
In Machine Learning, datasets are 2D grids (matrices):

Rows represent individual data samples (e.g., houses, patients, customers).
Columns represent characteristics or features (e.g., area, number of rooms, price).
We slice arrays using: array[row_indices, column_indices]. The colon : means "select all" along that direction.

indexing slicing
4. Data Filtering & Cleaning (Boolean Masking & np.where)
Datasets often contain mistakes, missing values, or outliers (e.g., negative salaries or zero values where it's impossible). NumPy allows us to filter these out easily.

np where
5. Statistical Summaries & Standardization (Broadcasting)
NumPy offers functions to calculate dataset metrics.

axis=0: Perform calculation column-wise (vertical down).
axis=1: Perform calculation row-wise (horizontal across).
mean and median
6. Reshaping & Flattening
AI models sometimes require inputs of specific shapes (e.g. flattening image pixels from a 2D matrix into a 1D vector).

Reshaping and flatten
7. Bonus: Matrix Multiplication (The Dot Product)
In neural networks, we multiply inputs by weight grids to make predictions. In NumPy, matrix multiplication is done using the @ operator or the np.dot() function.

Dot product
Normalization
Standardize input values for training a model using mean and standard deviation.

Calculate the column-wise mean of features matrix X below.
Calculate the column-wise standard deviation of X using np.std().
Standardize X in a single line using broadcasting.
Formula: 
X
n
o
r
m
a
l
i
z
e
d
=
X
−
m
e
a
n
s
t
d
normalization
NumPy Fundamentals
Welcome to Day 9 of your Data Science Journey! Today, we start learning about NumPy (Numerical Python), which is the foundational library for scientific computing and data analysis in Python.

What is NumPy?
NumPy is an open-source Python library that provides support for large, multi-dimensional arrays and matrices, along with a collection of high-level mathematical functions to operate on these arrays.

Why do we need NumPy in Data Science?
You might wonder: Why not just use standard Python lists? Standard Python lists are highly flexible because they can hold elements of different data types. However, this flexibility makes them slow and memory-intensive for large datasets. NumPy arrays resolve this limitation. Here is a comparison:

Feature	Python Lists	NumPy Arrays (ndarray)
Data Type	Heterogeneous (can store integers, strings, floats together)	Homogeneous (all elements must be of the same type)
Memory Layout	Non-contiguous (elements are pointers scattered in memory)	Contiguous (stored next to each other in memory)
Speed	Slow (requires type checking and pointer dereferencing)	Extremely fast (processed close to CPU/hardware speed)
Operations	Elements must be modified in loops	Supports vectorized operations (no loops needed)
🧠 Memory Structure Visualization:
Python List (Pointers to Objects):
[ List Object ] ──► [Pointer 0] ──► [ Integer Object: 1 ]
                    [Pointer 1] ──► [ Integer Object: 2 ]
                    [Pointer 2] ──► [ Integer Object: 3 ]

NumPy Array (Contiguous Blocks of Raw Bytes):
[ Array Metadata ] ──► [ 1 ][ 2 ][ 3 ] (Raw binary memory values in contiguous blocks)
Module 1: Creating NumPy Arrays & Inspecting Attributes
The core data structure of NumPy is the ndarray (N-dimensional array). Let's explore the various ways to create arrays and check their characteristics.

1.1 Creating Arrays from Lists
You can convert standard Python lists or tuples into arrays using np.array().

creating array from lists
1.2 Defining Array Data Types (dtype)
NumPy allows you to explicitly specify the data type of the elements during array creation using the dtype parameter. Common types include: np.int32, np.int64, np.float32, np.float64, and np.bool_.

data type
1.3 Built-in Functions for Array Creation
Creating empty, filled, or structured arrays is highly useful for numerical computation. NumPy provides standard helpers:

np.zeros(shape): Creates an array filled with 0s.
np.ones(shape): Creates an array filled with 1s.
np.arange(start, stop, step): Creates an array with values from start to stop (exclusive).
np.linspace(start, stop, num): Creates an array with num evenly-spaced values over a specified interval (inclusive).
np.eye(n): Creates an identity matrix of size 
n
×
n
.
np zeros np ones np arange np linspace np eye
1.4 Array Attributes
Every NumPy array has specific attributes that provide structural details:

.ndim: Number of dimensions (axes).
.shape: Dimensions of the array (represented as a tuple: (rows, columns)).
.size: Total number of elements in the array.
.dtype: Data type of elements.
.itemsize: Size of one array element in bytes.
Array Attributes
Module 2: Indexing in NumPy
Indexing allows you to select single values or complete subsets from an array.

2.1 1D Array Indexing
Works exactly like Python list indexing (using 0 for the first element, -1 for the last element).
1d array indexing

2.2 2D Array Indexing (Matrices)
In standard Python, a 2D list of lists is indexed using list_name[row][col]. In NumPy, you can do this more efficiently using a single set of square brackets: array[row, col].

2d array indexing
2.3 Boolean Indexing (Filtering / Masking) 🌟
Boolean masking is one of the most powerful indexing techniques in NumPy. It allows you to select elements that meet specific logical conditions.

Create a condition (mask): Evaluating an operation like arr > 5 returns a boolean array of the same shape.
Apply the mask: Passing the boolean array inside square brackets arr[mask] returns only elements where the condition is True.
boolean indexing
Modifying elements with Boolean masks:
You can modify values that meet specific criteria in one line, without any loops.
Boolean masking

Module 3: Slicing in NumPy (Views vs. Copies)
Slicing pulls out a range of elements using the [start:stop:step] format.

3.1 1D Slicing
1d slicing
3.2 2D Slicing
To slice a 2D matrix, specify row slicing and column slicing separated by a comma: matrix[row_start:row_stop, col_start:col_stop].
2d slicing

Day 7
30 June 2026
Assignment Questions
Question 1
Without importing any external module (like "collections"), write a Python function count_frequencies(label_list) that takes a list of labels and returns a dictionary where keys are the unique labels and values are their occurrence counts. Test your function with the following list: labels = ["tumor", "healthy", "tumor", "cyst", "tumor", "healthy"] Expected output: {"tumor": 3, "healthy": 2, "cyst": 1}
Answer 1
Question 2
Write a Python function is_prime(n) that checks if a number is prime. Then, write another function get_primes_in_range(start, end) that returns a list of all prime numbers between start and end (inclusive) by calling your is_prime function. Test your function with: get_primes_in_range(10, 50) Expected output: [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
Answer 2
Question 3
Write a recursive function recursive_power(base, exponent) that calculates the value of base raised to the power of exponent (where exponent >= 0). - Do not use the "**" operator or the "math" module. - Clearly identify the base case and the recursive case. - Test your function with base = 3 and exponent = 4 (Expected output: 81).
Answer 3
Question 4
Write a Python function sum_of_digits(n) that takes a positive integer n and returns the sum of its digits without converting the number to a string. (Hint: Use modulus % 10 and floor division // 10 inside a loop). Test your function with: sum_of_digits(12345) Expected output: 15 (since 1 + 2 + 3 + 4 + 5 = 15)
Answer 4
Question 5
Write a Python function calculate_precision_recall(actual, predicted) that takes actual ground-truth labels and model prediction labels. - Calculate: * True Positives (TP): actual is 1, predicted is 1. * False Positives (FP): actual is 0, predicted is 1. * False Negatives (FN): actual is 1, predicted is 0. - Calculate Precision and Recall using the formulas: Precision = TP / (TP + FP) Recall = TP / (TP + FN)
- Note: Your code must handle division-by-zero checks to prevent crashes. - Test your function with:
actual = [1,0,1,1,0,0,1,0,1,1]
predicted = [1,0,0,1,0,1,1,0,1,0]
Answer 5
Question 6
Write two functions:
a) format_names(learning_rate_val, batch_size_val) that prints the values formatted nicely, whereparameters comply with PEP 8 standards. b) parse_numbers_string(data_string) that takes a string of space-separated numbers (e.g., "1.52.30.94.1"),splits it, converts each element to a float, and returns the list.
Answer 6
Question 7
You are given a list of feature values containing noisy outliers:
features = [1.2,105.4,0.9,-45.2,2.1,1.8,99.8,-0.5]
Write a single-line list comprehension that:
1. Removes any outlier that is outside the range [-2.0, 10.0]. 2. Computes the square of the remaining valid feature values. Print both the original features list and the resulting squared valid features list.
Answer 7
Question 8
Write a Python function named log_training_run that accepts:
- One mandatory positional argument: model_name (str)
- Variable number of positional arguments: *metrics (representing loss values at different checkpoints)- Variable number of keyword arguments: **hyperparameters (like learning_rate, batch_size)
The function should:
1. Print the model name in uppercase. 2. Print the average metric value (rounded to 4 decimal places). If no metrics are provided, print awarningmessage. 3. Iterate and print all hyperparameters in the format: [Key] -> [Value]. Example Call:
log_training_run("ResNet50", 0.85, 0.42, 0.15, learning_rate=0.001, optimizer="Adam")
Answer 8
Question 9
Write a Python function convert_temperature(temp, to_scale) that converts a temperature: - If to_scale is "C", convert the temperature from Fahrenheit to Celsius using the formula: C=(F- 32)5/9.- If to_scale is "F", convert the temperature from Celsius to Fahrenheit using the formula: F=(C9/5)+32.- The function should return the converted value rounded to 2 decimal places. Test your function with Celsius to Fahrenheit (37, "F") and Fahrenheit to Celsius (98.6, "C").
Answer 9
Question 10
In Natural Language Processing (NLP), Jaccard Similarity measures the similarity between twosetsofwords (documents) and is defined as:
Jaccard Similarity = Size of (Set A Intersection Set B) / Size of (Set A Union Set B)
Write a Python function jaccard_similarity(doc1, doc2) that:
1. Takes two strings, splits them into words, and converts them to lowercase. 2. Converts the word lists into sets. 3. Calculates and returns the Jaccard Similarity score (a float between 0.0 and 1.0). Test your function with:
doc1 = "Python is great for machine learning" doc2 = "Machine learning in Python is awesome"
Answer 10
Question 11
Write a Python program that searches a list of sensor reading floats for any anomaly (definedas anyvaluestrictly less than 0.0 or strictly greater than 100.0). - If an anomaly is found, print the index and the anomalous value, and terminate the loop immediatelyusinga break statement. - If the loop completes and no anomaly is found, print "All sensor readings are normal." usingPython'sunique else clause for loops. Test your program with these two lists:
readings_1 = [12.5,45.2,98.9,0.5,76.1]
readings_2 = [12.5,45.2,-1.2,98.9,105.4]
Answer 11
Question 12
Write a recursive function decimal_to_binary(n) that takes a positive decimal integer n and returnsitsbinaryrepresentation as a string. - Hint: Think about dividing by 2 and taking the remainder. - Base Case: Identify what the function should return if n == 0. - Test it with n = 10 (Expected output: "1010") and n = 25 (Expected output: "11001").
Answer 12
Question 13
Write a Python function bitwise_check(num) that uses bitwise operators (do NOT use the modulus%operator, multiplication *, or division / operators) to:
a) Determine if num is odd or even (Hint: Use bitwise AND &). b) Multiply num by 4 (Hint: Use left shift <<). c) Perform floor division of num by 2 (Hint: Use right shift >>). Test your function with num = 12 and num = 15.
Answer 13
Question 14
You have raw data records containing user info as tuples:
raw_data = [(25, "Dev", "Delhi"), (30, "Aarav", "Mumbai"), (25, "Dev", "Delhi"), (22, "Neha", "Delhi"),(30,"Aarav", "Mumbai")]
Write a Python program that:
1. Deduplicates the records using a Set and converts it back to a list of unique records. 2. Sorts the unique records by age in descending order. 3. Prints the final sorted unique list.
Answer 14
Question 15
Write a Python function is_palindrome(text) that checks if a given string is a palindrome (reads thesameforward and backward). The function should ignore spaces, punctuation, and capitalization. Test your function with: - "A man a plan a canal Panama" (Expected output: True)
- "Machine Learning" (Expected output: False)
Answer 15
Question 16
When feeding images to neural networks, checking dimensions is crucial. Write a Python functionvalidate_image_shape(shape_tuple) that: - Receives a tuple representing image shape: (height, width, channels). - Returns True if:
1. The image is square (height == width). 2. The image has either 1 channel (grayscale) or 3 channels (RGB). - Returns False otherwise. Test the function with (224, 224, 3), (128, 256, 3), and (512, 512, 4).
Answer 16
Question 17
Casting a list containing duplicate elements to a Set (e.g., unique_list = list(set(original_list))) removesduplicates, but it does not guarantee that the original order of elements is preserved. Write a Python function deduplicate_preserve_order(input_list) that removes duplicate elements fromalistwhile keeping the exact order of their first occurrence. Test your function with:
sample_list = ["apple", "banana", "apple", "cherry", "banana", "date"]
Expected output: ["apple", "banana", "cherry", "date"]
Answer 17
Question 18
Given two lists:
student_names = ["Aarav", "Dev", "Neha", "Priya"]
scores = [88, 95, 78, 92]
Write a single for loop that uses both enumerate and zip to print the rank, name, and score of eachstudentinthe following format:
Rank 1: Aarav scored 88/100
Rank 2: Dev scored 95/100
Rank 3: Neha scored 78/100
Rank 4: Priya scored 92/100
Answer 18
Day 8
2 July 2026
Pandas Essentials — DataFrames and Data Manipulation
we transition to Pandas (Python Data Analysis Library), the standard Python package used to load, clean, analyze, and transform tabular datasets.

What is Pandas?
Pandas is an open-source Python library that provides high-performance, easy-to-use data structures and data analysis tools. It is built on top of NumPy, meaning it inherits NumPy's speed while adding indexable rows and columns.

Why do we need Pandas in Data Science?
Standard Python lists and dictionaries are highly flexible but slow for doing heavy data calculations. NumPy arrays are extremely fast but can only hold a single data type (homogeneous) and lack labeled columns or rows.

Pandas combines the best of both worlds: it handles tables of mixed data types (heterogeneous) and allows us to reference columns by name and rows by indices.

Feature	Python Lists / Dicts	NumPy Arrays	Pandas DataFrames / Series
Structure	Unstructured or Nested	Homogeneous N-D Array	Heterogeneous Tabular 2D Grid / 1D Columns
Row/Col Labels	Index only / Dict keys	Numeric index only	Custom Index & Column Labels
Data Types	Mixed (slow)	Homogeneous (fast)	Mixed per column (fast, built on NumPy)
Missing Data	None (manual check)	nan (limited support)	NaN / None (built-in automatic alignment & handling)
🧠 Data Structures Visual representation:
Pandas Series (1D column with index):
       Index    Values
         0  ──►  23
         1  ──►  45
         2  ──►  31

Pandas DataFrame (2D table made of aligned Series columns):
       Index      Name      Age     Income
         0   ──►  Alice     23      50000
         1   ──►  Bob       45      85000
         2   ──►  Charlie   31      62000
Module 1: Pandas Data Structures (Series & DataFrames)
The two primary structures in Pandas are the Series (1-dimensional) and the DataFrame (2-dimensional).

Series: A one-dimensional labeled array capable of holding any data type (integers, strings, floating point numbers, Python objects, etc.).
DataFrame: A two-dimensional labeled data structure with columns of potentially different types, like a spreadsheet or SQL table.
Example pandas Pandas example 2
Module 2: Reading Data & Dataset Inspection
Usually, datasets are loaded from external files (like CSV or Excel). We use pd.read_csv() to load CSV files.

data csv dtypes df shape and info df head and tail df columns
Day 9
3 July 2026
Module 3: Slicing & Selecting Data
Extracting subsets of columns and rows is standard practice.

Column Selection: Select columns using brackets df['col_name'] or a list of columns df[['col1', 'col2']].
Positional Slicing (.iloc): Select rows and columns by integer index position .iloc[row_idx, col_idx].
Label-based Indexing (.loc): Select rows and columns by labels .loc[row_label, col_label].
slicing pandas
Module 4: Boolean Indexing: Filtering Rows
In Machine Learning, we often filter records based on specific criteria (e.g. selecting rows where income is above a threshold).

Wrap conditions in parentheses.
Use bitwise operators: & for AND, | for OR, ~ for NOT.
boolean indexing nad masking
Module 5: Cleaning Missing Data (NaNs)
Real-world datasets contain gaps (represented as NaN — Not a Number). Machine Learning models cannot be trained with missing inputs. We must handle them:

Detecting Nulls: Check null value counts per column using .isnull().sum().
Strategy A (Imputation): Fill NaNs using .fillna().
Strategy B (Deletion): Remove rows containing NaNs using .dropna().
missing values
Module 6: Groupby & Aggregations
Analyzing stats by grouping categories is essential (e.g. comparing average income of customers who purchased vs those who didn't). We use .groupby() followed by an aggregation function like .mean(), .sum(), .count().
group by example

Day 10
6 July 2026
Data Visualization — Matplotlib and Seaborn (For Beginners!)
Welcome to Day 8! Now that you know how to organize data with Pandas and NumPy, it's time to learn the most fun part of coding: drawing pictures with numbers!

Why do we visualize data?
Imagine someone gives you a list of 1000 numbers. It is almost impossible to find the pattern by just reading them! But if you plot them as dots or lines on a screen, you might see a hidden shape, a trend going up, or a single weird point way off in the corner.

Today, we will learn:

Matplotlib: Our digital drawing board where we draw lines, bars, and dots.
Seaborn: Our magic paint box that sits on top of Matplotlib and makes our charts look beautiful and modern.
Let's import our tools first!
install matplotlib
matplotlib
seaborn and pandas
example of data visualization

Module 1: Matplotlib (Our Drawing Canvas)
Matplotlib is like a piece of graph paper where we can draw whatever we want. We use plt to draw lines, bars, and scatter dots.

📈 Task 1: Line Plots (Tracking a Superhero's Speed)
A Line Plot connects sequential dots with lines to show how something changes over time.

Story: Imagine tracking a superhero's flight speed as they train over 5 days.
What we learn from this plot (Plot Insight): Identifying Trends! It tells us whether their speed is going up (improving) or going down, and how fast they are progressing.
line plot example of line plot
📊 Task 2: Bar Plots (Comparing Favorite Treats)
A Bar Plot uses vertical columns to compare different groups or categories of things.

Story: We asked our friends how many treats they ate this week. We want to see which treat was the most popular!
What we learn from this plot (Plot Insight): Comparing Categories! We can instantly see which treats were eaten the most (highest bar) and which were eaten the least (lowest bar) without reading a table of numbers.
Bar plot
📍 Task 3: Scatter Plots (Treasure Map Hunt!)
A Scatter Plot shows individual dots at specific (X, Y) coordinates, without connecting them. It is like placing flags on a map.

Story: Imagine you are looking at a treasure map grid. Each star is where a player found a hidden treasure chest.
What we learn from this plot (Plot Insight): Spotting Relationships and Clusters! It shows where the points group together (clusters of gold!) or if they follow a pattern (like a diagonal line showing that treasures are found further north as you go east).
scatter plot
Module 2: Seaborn (The Magic Paintbrush)
Seaborn is built on top of Matplotlib. It handles all the complex styling details automatically, making our charts look professional and polished with very little code.

Day 11
7 July 2026
📊 Task 4: Histograms & KDE (Candy Count Distribution)
A Histogram groups individual numbers into "bins" (ranges) and shows columns representing how many items fall into each range.

Story: Imagine 30 kids count how many candies they collected at a party. We want to see how candy counts are distributed.
What we learn from this plot (Plot Insight): Data Distributions! We learn how our data is spread out. Are the candy counts mostly centered around a single number (symmetrical/normal distribution)? Or are they skewed (e.g., almost everyone got very few candies, or almost everyone got a lot)? The smooth KDE curve line shows the general shape of this distribution density.
Histogram Plot
📦 Task 5: Box Plots (Outlier Detection in Frog Jumps)
A Box Plot summarizes a dataset's distribution using a box and lines. It is the absolute best tool for spotting outliers (extreme numbers that are weirdly different from the rest).

Story: We measured how far 10 frogs can jump (in feet). Most frogs jumped between 4 and 8 feet, but one "super-frog" jumped 18 feet!
What we learn from this plot (Plot Insight): Detecting Outliers & Quartiles!
The box in the middle shows where the middle 50% of the frogs jumped.
The line inside the box is the median (the middle score).
The whiskers (lines extending from the box) show the normal min and max ranges.
The single dot way outside the whiskers represents our outlier (the super-frog jump!).
Box plot
🌡️ Task 6: Correlation Heatmaps (What makes a Video Game popular?)
A Correlation Heatmap is a grid of colored cells showing how strongly different numeric columns are related to each other.

Story: We want to understand what makes a video game popular. We analyze Play Time, Popularity Score, and Game Difficulty.
What we learn from this plot (Plot Insight): Understanding Correlation!
Correlation values range from -1.0 to 1.0.
Close to 1.0 (Positive): Features grow together (e.g., Play Time and Popularity have a strong positive correlation). Colored in warm colors (red/orange).
Close to -1.0 (Negative): As one goes up, the other goes down (e.g., Game Difficulty and Popularity might have a negative correlation because hard games can frustrate players!). Colored in cool colors (blue).
Close to 0.0: The features have no relationship.
correlation heatmaps
💡 Let's Review: The Visual Cheat Sheet!
When should you use each chart?

Line Plot: Use this to show a trend over time (e.g., height growing each year).
Bar Plot: Use this to compare categories (e.g., number of students who like apples vs bananas).
Scatter Plot: Use this to show individual coordinates and find clusters (e.g., positions on a coordinate plane).
Histogram: Use this to show distribution (e.g., how many students got scores in the 70s, 80s, or 90s).
Box Plot: Use this to spot outliers (e.g., finding the single giant height in a primary school class).
Heatmap: Use this to see how multiple columns correlate together.
Day 12
8 July 2026
Exploratory Data Analysis (EDA) — Detective Work on House Prices! 🕵️‍♂️🏠

We have a case file of over 21,000 houses in King County, USA. Some are tiny, some are huge, some are cheap, and some cost millions of dollars!

Our Mission: Find out what makes a house expensive or cheap! We will use our "spy gear" (Python libraries) to look for clues, draw pictures, and map out connections in the data. This is what data scientists call Exploratory Data Analysis (EDA).

🔍 Step 1: Load Our Spy Gear (Libraries)
First, we need to gather our tools:

Pandas 🐼: Our case file organizer. It helps us read and sort tables.
NumPy 🔢: Our magnifying glass for fast math operations.
Matplotlib & Seaborn 🎨: Our digital drawing board and magic paint box to paint pictures of numbers.
example 3
Step 2: Load the Dataset
Loading the dataset means importing the data file into Python so it can be analyzed, cleaned, and used for Machine Learning. After loading, the data is stored as a DataFrame, making it easy to access and work with.
Load the dataset

✂️ Step 3: Simplifying the Clues (Keeping Only What We Understand)
The raw dataset has columns like sqft_living15 and lat (latitude) which can be confusing. Let's focus only on the most fun and intuitive features that we all understand!

We will keep:

price: The price of the house (Target value)
bedrooms: How many bedrooms it has
bathrooms: How many bathrooms it has
sqft_living: The size of the house (living space in square feet)
floors: How many stories/floors the house has
waterfront: If it has a lake/beach view (1 = yes, 0 = no)
yr_built: The year the house was built
condition: How clean/well-maintained the house is (1 = poor, 5 = excellent)
Step 3
📊 Step 4: The Detective Statistics
Let's get a quick summary. What is the average price? When was the oldest house built? What is the size of the biggest house? We can do this easily with .describe()!
step 4

📈 Step 5: Visualizing Clue 1 — The Price Mountain (Univariate Analysis)
Let's look at the distribution of the house prices. Are most houses cheap, average, or extremely expensive? We will plot a histogram to see the "Price Mountain" shape.
step 5

🛏️ Step 6: Visualizing Clue 2 — The Bedroom Count
Let's check how many bedrooms most houses have. What is the most common number? And look out for any crazy outliers (like a house with 33 bedrooms!) using a countplot.
Step 6

📏 Step 7: Connecting the Dots — Size vs. Price (Bivariate Analysis)
Let's check if bigger houses always cost more. We will draw a scatter plot where every dot represents a house. If the dots trend upwards, it means: Larger House = Higher Price!
step 7

🌊 Step 8: Waterfront Houses — Living by the Lake (Bivariate Analysis)
Does living near a beach or lake make a house more expensive? Let's check with a box plot which shows the median and spread of prices.
step 8

🛠️ Step 9: House Condition — Does Neater Mean Costlier?
How does the condition of the house affect its price? Let's plot the average price for each condition rating (1 is messy, 5 is perfect!).
step 9

🗺️ Step 10: The Detective's Map — The Connection Matrix
Let's draw a heatmap! It shows correlation (from -1 to +1). If two features are close to +1, they move together like best friends. If they are close to 0, they don't affect each other.
step 10

Day 13
9 July 2026
Data Preprocessing — Washing & Sorting our Lego Blocks! 🧼🧱
we need to prepare our house data for our Machine Learning Robot.

Why do we do Preprocessing? Machine learning models are like smart robots, but they are also very picky. They only eat clean, neat, and scaled numbers. If we feed them messy data, they will output garbage (Garbage in, Garbage out!). Preprocessing is like washing and sorting Lego blocks before building a castle.

🧼 Step 1: Import Preprocessing Gear & Load Data
Let's import our libraries and load the dataset we saved yesterday.
install scikit learn
example of scikit learn

🧩 Step 2: The Mystery of the Missing Values (Imputation)
Real-world data often has blanks (missing values). To practice resolving this, let's randomly hide the birth year (Year_Built) for 100 houses and learn how to solve it!

Analogy: Filling in the Blanks
We call this Imputation. If a house's build year is missing, we fill it using the median (the middle-of-the-road year). Why the median instead of the mean? Because the median is robust and won't get pulled away by one or two extremely old castles!

🤠 Step 3: Taming the Giants (Outlier Capping)
Remember the house with 33 bedrooms? Or giant mansions? Extreme values are like Giants in our dataset. They confuse our ML robot during training. We can use a trick called IQR (Interquartile Range) Capping to trim their tall hats so they fit in our room, without deleting the data!
example of scikit

example of scikit 2 example of scikit 3
⚖️ Step 4: Balancing the Scales (Feature Scaling)
Why scale?

Size range: 290 to 4,234 sqft.
Bedroom range: 1 to 5 rooms. Because house size numbers are so much bigger, the robot will think size is thousands of times more important than bedroom count!
We have two common scaling methods:

MinMaxScaler (0 to 1 scaling): Shrinks data so the smallest value becomes 0 and the largest becomes 1. Like shrinking a giant Lego model to fit in a pocket!
StandardScaler (Average scaling): Centers data so the average becomes 0. If you are average height, you are 0. If you are taller, you get a positive score; if shorter, a negative score.
If you feed this data straight into an AI algorithm, the algorithm will look at the massive numbers in the "Price" column and assume it is way more important than the "Bedrooms" column, just because the numbers are bigger.
step 4 valued

🏷️ Step 5: Translating Words to Numbers (One-Hot Encoding)
Machine learning robots don't read words, they only read numbers! If we have a category like "Neighborhood" (with values like Budget, Mid-Range, Premium), how do we explain this to the robot?

The Flag Game (One-Hot Encoding)
We create new columns representing each word flag. A house gets a 1 if it matches, and 0 if it doesn't.
step 5

🎉 Step 6: Final Review & Saving the Preprocessed Lego Blocks!
Let's select our final preprocessed features and save them to a file. Our dataset is now perfectly clean and ready to train any AI model!
step 6

Day 14
13 July 2026
Linear Regression — Training our First AI Robot to Predict House Prices! 🤖📈
What is Linear Regression?
Imagine you are looking at a scatter plot of house sizes vs. prices. You notice that as size increases, price generally goes up. If you took a pencil and drew a straight line through the center of those points to show the trend, you would be doing manual linear regression!

In machine learning, we let the computer (our robot) find the mathematically perfect straight line that fits the data. Once the robot has this line, it can use it to predict the price of any new house just by looking at its size!

🔌 Step 1: Import our Tools & Load the Clean Data
Let's import our favorite libraries: pandas, numpy, matplotlib, and seaborn. We will also import the LinearRegression model and splitting/evaluation tools from scikit-learn (sklearn). Example LR

🎓 Step 2: Splitting the Work (Train / Test Split)
Before we train our model, we must split our dataset into two sets:

Training Set (80%): The dataset our robot will study to learn the patterns and relationships.
Testing Set (20%): The dataset we will use to test our robot on "unseen" questions to see how smart it really is.
The Math Exam Analogy 📝
If you study for a math test using practice questions, and the teacher gives you the exact same practice questions on the actual exam, you might get a 100% just by memorizing the answers. You wouldn't prove you actually understand math! To test if you truly understand math, the teacher must give you new, unseen questions on the exam. Similarly, we train the model on training data, and evaluate it on test data. example 2 lR

🤖 Step 3: Simple Linear Regression (One Clue)
Let's start simple. We will train our robot using only one clue: Scaled_size (the size of the house) to predict the house price. example 3 LR

🧠 Step 4: Looking Inside the Robot's Brain
Remember the equation of a line from algebra class? $$ y = m \cdot x + c $$ Where:

y
 is the predicted house Price
x
 is the scaled Size (Scaled_size)
m
 is the Slope (Coefficient) — how much the price increases per unit size
c
 is the Intercept — the baseline price of a house if its size was 0
Let's inspect the values of 
m
 and 
c
 that our robot learned!
LR

📊 Step 5: Visualizing the Best-Fit Line
Let's plot the actual test houses (as dots) and overlay our robot's prediction line (in red)! example 4 lr

🚀 Step 6: Multiple Linear Regression (All Clues!)
Using just the house size gets us a good start, but houses are complex! They have bedrooms, bathrooms, floors, and are in different neighborhoods.

Let's train a new model using all our preprocessed features to see if our robot gets smarter when we give it more clues! example 5 lr

🏠 Step 7: Predicting a Custom House Price
Let's play around and ask our Multiple Regression model to predict the price of a custom house that we specify!

Here is the order of features the model expects:

bedrooms
bathrooms
Scaled_size
floors
waterfront
sqft_living
condition
Loc_Budget
Loc_Mid-Range
Loc_Premium
example 6 lr
🎯 Step 8: How Do We Know If Our Model Is Accurate? (Model Evaluation)
Now that we have trained both the Simple Linear Regression model and the Multiple Linear Regression model, how can we know how accurate they are? How do we measure the intelligence of our AI models?

In machine learning, we evaluate regression models on the test set (our "exam paper") using two key metrics:

1. Mean Absolute Error (MAE) 💸
What is it? MAE measures the average size of the mistakes our model makes. On average, how many dollars off are our predictions from the actual prices?
Analogy: If a house actually sold for $300,000, and our model predicted $280,000, the error is $20,000. MAE is the average of these absolute errors for all houses in our test set.
How to read it: Lower is better! A lower MAE means the robot's predictions are closer to the real prices on average.
2. 
R
2
 Score (Coefficient of Determination) 📈
What is it? This score (ranging from 0 to 1, or 0% to 100%) tells us how much of the variance in house prices can be explained by our clues.
Scale:
0.0 (0%) means the model is useless (it just guesses the average house price every time).
1.0 (100%) means the model is perfect (it predicts every house price with 100% precision).
How to read it: Higher is better! An 
R
2
 score of 0.70 means our clues explain 70% of why house prices go up or down.
Let's write the code to evaluate both models and compare them side-by-side! step 8 lr

Day 15
14 July 2026
Polynomial Regression — Teaching our Robot to Curve! 🤖〰️
Welcome back, Data Builders! Yesterday, we trained our first Linear Regression model to predict house prices using straight lines.

But what if the relationship between our clues (like house size) and the price isn't a straight line? What if it's curved? Today, we are going to teach our AI robot how to bend the line to capture curves using Polynomial Regression!

🎢 The Roller Coaster Analogy: What is Polynomial Regression?
Imagine you have a robot friend.

Linear Regression: The robot is only allowed to draw straight lines with a ruler. If our data points form a straight path, the robot does a great job. But what if the data points go up and down like a roller coaster or a smile? A straight line will miss most of the points!
Polynomial Regression: We give the robot a flexible ruler that can bend! This allows the robot to draw curves to fit the dots much better.
📏 How Do We Know if Our Robot is Smart? (Our Metrics)
To see how well our robot is doing, we check two things:

MAE (Mean Absolute Error) 🎯:
Think of this as the "Average Miss."
If a house actually costs $300,000, and our robot guesses $280,000, it missed by $20,000.
MAE calculates the average amount our robot misses by across all houses. Smaller is better!
Accuracy (R² Score) 🧠:
Think of this as the "Robot's Grade."
It tells us how much smarter our robot is compared to a simple guesser that just guesses the average price of all houses.
A score of 1.0 (or 100%) means a perfect grade (zero mistakes!).
🔌 Step 1: Import our Tools & Load the Clean Data
Let's import our favorite libraries and load the same preprocessed house dataset kc_house_preprocessed.csv. step 1 pl

🤖 Step 2: Train the Bendy Line Robot (Polynomial Regression)
We will train a Polynomial Regression model of Degree 2. This creates a squared feature (
S
i
z
e
2
) which lets the robot bend the line to capture the curve.

step 2 polynomial
📈 Step 3: Measure the Robot's Performance
Let's see how well our robot predicts house prices on the test data by calculating the MAE (Average Miss) and Accuracy (
R
2
 Score).

step 3 pl
🎨 Step 4: Visualize the Curved Polynomial Line
Now let's draw the actual house data points and overlay the curved line our robot learned. This is much easier to explain to children! polynomial

Day 16
15 July 2026
Ridge & Lasso Regularization — Putting a Leash on our Robot! 🎗️🪓
But sometimes, if we allow our robot to bend the line too much (like using a very high degree curve), it goes completely wild! It tries too hard to touch every single dot in our training set, making the line look like a crazy zig-zag. This is called Overfitting.

Today, we are going to learn how to tame our robot using a technique called Regularization—which is basically putting a leash on the robot so it draws smooth, sensible curves!

🎓 The "Try-Hard Student" Analogy: What is Overfitting?
Imagine two students studying for a math test:

The Memorizer (Overfitting): This student memorizes the exact numbers from the practice questions. When they see the exact same questions, they get 100%. But on the real test with new numbers, they get a bad grade because they didn't learn the general pattern.
The Smart Learner (Regularization): This student focuses on learning the general rules and patterns. They might miss a few practice questions, but they get a great grade on the real test because they can handle new numbers!
Regularization is how we force our robot to be a Smart Learner rather than a Memorizer.

🎗️ The Two Types of Leashes
We have two popular leashes to control our robot:

Ridge Regression (L2 Penalty) 🎗️:
The Gentle Leash: It shrinks all the weights of the curve closer to zero, but doesn't make any of them exactly zero. It dampens the wild swings and makes the curve nice and smooth.
Lasso Regression (L1 Penalty) 🪓:
The Strict Leash: It is very strict and shrinks some weights to exactly zero! This means it completely throws away clues it thinks are useless, helping the robot focus only on the most important details.
🔌 Step 1: Import our Tools & Load the Clean Data
Let's import our favorite libraries and load the same preprocessed house dataset kc_house_preprocessed.csv. ridge 

🤖 Step 2: The Wild Robot (No Leash / Overfitting)
Let's see what happens when we train a Degree 6 Polynomial model without any regularization. The robot has absolute freedom to bend the line as much as it wants. ridge 2

🎗️ Step 3: The Gentle Leash (Ridge Regularization)
Now let's apply the Ridge leash (L2) to our Degree 6 Polynomial. This leash gently shrinks all the curve weights to make the curve smoother. ridge 3

🪓 Step 4: The Strict Leash (Lasso Regularization)
Let's see the Lasso leash (L1) in action. Lasso will try to throw away useless polynomial terms by setting their weights to exactly zero. ridge 4

🎨 Step 5: Draw the Curves!
Let's draw all the models on the same graph to see how the regularized leashes (Ridge and Lasso) keep the line from going wild compared to the unregularized model! ridge 5

Classification & Logistic Regression
Unlike regression (where we predict continuous numbers, like house prices), classification is all about predicting categories or labels.

We will use the famous Titanic dataset (train.csv) to learn about two major types of classification:

Binary Classification: Predicting between exactly two outcomes (e.g., Did a passenger survive? Yes or No / 1 or 0).
Multiclass (Multilevel) Classification: Predicting between three or more outcomes (e.g., What passenger class was someone in? Class 1, Class 2, or Class 3).
What is Classification?
Binary Classification: The target variable has only two possible values.
Example: Email is Spam (1) or Not Spam (0).
Example: Passenger Survived (1) or Did Not Survive (0).
Multiclass Classification: The target variable has three or more possible values.
Example: Predict weather (Sunny, Rainy, Cloudy, Snowy).
Example: Predict Passenger Class (1st Class, 2nd Class, or 3rd Class).
Section 0: Imports & Setup
Let's start by importing the necessary python libraries:

pandas and numpy for data manipulation.
matplotlib and seaborn for visualization.
scikit-learn for machine learning algorithms and evaluation metrics.
logistic
Section 1: Load Data & Exploration
We will load the Titanic dataset from train.csv. Let's inspect it to see what information we have about the passengers. logistic 2

Preprocessing the Data
Machine Learning algorithms require numbers to work, but our dataset has:

Missing values (e.g., some ages are missing).
Categorical text values (e.g., 'Sex' is 'male' or 'female').
Let's clean this up in a very simple way:

Fill missing values in Age with the median age.
Fill missing values in Embarked with the most common value (mode).
Convert the Sex column to a binary number (1 for female, 0 for male) so the computer can understand it.
logistic 3
Section 2: Binary Classification (Predicting Survival)
In this section, we want to answer a binary question: Did the passenger survive?

Target (y): Survived (1 = Yes, 0 = No)
Features (X): Age, Fare, SibSp (siblings/spouses aboard), Parch (parents/children aboard), and IsFemale (gender).
Intuition: Logistic Regression & The Sigmoid Function
How does Logistic Regression work?

It calculates a weighted sum of features, just like Linear Regression.
It passes this sum through a special function called the Sigmoid Function.
The Sigmoid function squashes any number into a value between 0 and 1. This value can be interpreted as a probability (e.g., "The passenger has an 80% chance of survival").
If probability >= 0.5, we predict Survived (1). If probability < 0.5, we predict Not Survived (0).
Let's visualize the Sigmoid function: logistic 4

Step 1: Split the Data
We split our data into a Training set (to train our model) and a Testing set (to test how well it performs on unseen data). logistic 5

Step 2: Train the Model
Let's fit the LogisticRegression model on our training data. split 2

Step 3: Make Predictions and Evaluate
Now, let's predict the survival status for our testing set and evaluate how well our model did.

We will look at:

Accuracy: The percentage of passengers we correctly predicted.
Confusion Matrix: A table showing correct predictions vs. incorrect predictions:
True Negatives (TN): Predicted Did Not Survive, actually Did Not Survive.
True Positives (TP): Predicted Survived, actually Survived.
False Positives (FP): Predicted Survived, actually Did Not Survive.
False Negatives (FN): Predicted Did Not Survive, actually Survived.
Classification Report:
Precision: Out of all predicted survived, how many actually survived?
Recall: Out of all who actually survived, how many did we find?
F1-Score: The balance between Precision and Recall.
step 3
Section 3: Multiclass (Multilevel) Classification (Predicting Passenger Class)
In this section, we transition to a multiclass problem: What Passenger Class was the passenger in?

Target (y): Pclass (1 = 1st class [Upper], 2 = 2nd class [Middle], 3 = 3rd class [Lower])
Features (X): Survived, Age, Fare, SibSp, Parch, IsFemale
Since there are three classes here, it is a multiclass (multilevel) classification problem!

How does Logistic Regression handle Multiclass?
By default, Logistic Regression is a binary classifier. However, it can solve multiclass problems using two common approaches:

One-vs-Rest (OvR) or One-vs-All: The model trains a separate binary classifier for each class (e.g., Class 1 vs. Not Class 1, Class 2 vs. Not Class 2, and Class 3 vs. Not Class 3). The class with the highest probability is selected.
Multinomial (Softmax): The model predicts probabilities across all classes simultaneously using the Softmax function (a generalization of the Sigmoid function for multiple classes).
section 3
Train the Multiclass Model
We will set the multi_class parameter to 'multinomial' (which uses the Softmax function) and train the model. section 4

Evaluate the Multiclass Model
Let's see how our model performs when classifying passengers into Class 1, 2, or 3. multicast model

Section 4: Comparing Binary vs. Multiclass
Let's recap the differences in a simple summary table:

Aspect	Binary Classification	Multiclass Classification
Number of Classes	Exactly 2 (e.g., 0 or 1, Yes or No)	3 or more (e.g., 1, 2, 3)
Example in Notebook	Predicting Survival (Survived)	Predicting Class (Pclass)
Underlying Function	Sigmoid Function	Softmax Function (or One-vs-Rest)
Confusion Matrix Size	
2
×
2
 matrix	
N
×
N
 matrix (where $N = $ number of classes)
Output Interpretation	Probability of the positive class (e.g., 75% survival)	Probability distribution over all classes (e.g., 10% Class 1, 30% Class 2, 60% Class 3)
Day 17
16 July 2026
Decision Trees & Random Forests
Project: Titanic Passenger Survival Prediction (continued)
What We Will Cover Today (2-Hour Class)
Block	Time	Topic
1	0:00 – 0:20	Tree-based models intuition — splitting and Gini impurity
2	0:20 – 0:40	Fitting Decision Trees & Visualizing Tree Splits
3	0:40 – 1:05	Regularizing Trees — tuning max_depth and leaf size
4	1:05 – 1:30	Ensemble learning intuition & Random Forests
5	1:30 – 1:45	Feature Importance — tree-based vs. logistic regression
6	1:45 – 2:00	Grand Classifier Comparison & Exercises
Why Tree-Based Models?
Decision Trees and Random Forests make no such assumptions. They split the data recursively based on feature thresholds: "Is Age <= 6.5?" → "Is IsFemale <= 0.5?".

Property	Logistic Regression	Decision Trees / Random Forests
Linearity	Assumes linear boundary	Non-linear boundaries natively
Scaling	Sensitive to feature scaling	Scaling-invariant (splits don't care about units)
Interactions	Must engineer interaction terms	Captures feature interactions automatically
Interpretability	Coefs show log-odds impact	Highly visual (trees); feature importance (forests)
Today, we will apply these models to classify Titanic passengers into Survived (1) or Did Not Survive (0).

Section 0: Imports & Setup
section 0
Section 1: Load Data & Preprocessing
We load the Titanic dataset from train.csv and apply the same simple preprocessing we learned in Day 14:

Fill missing Age values with the median age.
Fill missing Embarked values with the most common port (mode).
Convert the Sex column to a binary number IsFemale (1 for female, 0 for male).
section 1
Section 2: How Decision Trees Split Data
A decision tree finds splits that maximize the homogeneity (purity) of the resulting child nodes. The default measure is Gini Impurity:

Gini = 1 − Σ (p_i)²
Where p_i is the probability of class i in the node. For binary classification (survived vs. did not survive):

Gini = 0 → Perfect purity (all samples belong to a single class, either everyone survived or everyone died).
Gini = 0.5 → Maximum impurity (exactly 50% survived and 50% died).
At each step, the tree searches over all features and split points to find the partition that yields the largest decrease in Gini Impurity (Information Gain).

Section 3: Training an Unconstrained Decision Tree
Let's train a Decision Tree without limiting its growth (max_depth=None) and observe its performance. section 3

Section 4: Visualizing Shallow Decision Trees
By limiting the tree's growth (max_depth=3), we can plot and inspect the splitting decisions. section 4

Section 5: Regularization — Tuning Tree Hyperparameters
To solve the overfitting problem, we must regularize the tree by limiting its growth. The primary hyperparameters are:

max_depth: Max length of path from root to leaf.
min_samples_split: Minimum training samples required to split a node.
min_samples_leaf: Minimum training samples required to be in a leaf node.
Let's sweep max_depth to locate the optimal bias-variance trade-off. section 5

Section 6: Ensemble Methods — Random Forests
A single decision tree has high variance (prone to overfitting). Random Forests resolve this by building an ensemble of trees and averaging their predictions (bagging).

The Recipe of a Random Forest:
Bootstrap Aggregation (Bagging): Each tree is trained on a random sample of the training dataset selected with replacement.
Feature Subspace Sampling: At each split, only a random subset of features is considered (e.g., sqrt(n_features)). This decorrelates the trees, making their collective vote more stable.
Voting: The forest outputs the class that receives the majority of votes from the individual trees.
Section 7: Fitting a Random Forest Classifier
We train a RandomForestClassifier with 100 trees and limit max_depth to prevent overfitting. section 7

Section 8: Feature Importance — Trees vs. Logistic Regression
Decision Trees and Random Forests estimate feature importance based on Gini Importance (Mean Decrease in Impurity). It tracks how much a feature's splits reduce node impurity across the entire ensemble.

Let's plot and compare the Random Forest feature importances with Logistic Regression coefficients from Day 14. section 8

Section 9: Grand Classifier Comparison
Let's put the classifiers head-to-head on the test set. section 9

Day 18
17 July 2026
Introduction to Clustering (Unsupervised Learning)
Project: Customer Segmentation for Retail Marketing — Mall Customers
In Unsupervised Learning, we have no target labels (
y
). We just have data points, and our goal is to find natural groups, patterns, or structures within them.

Real-World Analogy 💡
Imagine you have a jar full of coins from different countries. You don't know which country each coin belongs to, but you notice some are made of copper, some of silver, some are large, and some are small.

If you group them by:

Size
Color/Material
Weight
You will naturally group all the US pennies together, all the euro cents together, and all the quarters together. Even without labels (without anyone telling you which coin is which), you grouped them based on similarities. That is clustering!

What We Will Cover Today:
Supervised vs. Unsupervised Learning — What is the key difference?
The K-Means Clustering Algorithm — How does it work step-by-step?
Exploring the Mall Customers Dataset — Loading and checking our retail data.
Feature Scaling — Why scaling is critical for distance-based models.
Building the K-Means Model — Fitting K-Means on our scaled data.
Visualizing & Interpreting Clusters — Drawing and understanding our customer segments.
The Elbow Method — How to mathematically find the optimal number of groups.
Step 1: Loading the Tools (Libraries)
First, we need to import the Python libraries we will use:

Pandas: For reading and examining our dataset.
Numpy: For mathematical operations.
Matplotlib & Seaborn: For plotting beautiful charts.
Scikit-Learn (sklearn): To perform standard scaling and run the K-Means clustering algorithm.
step 1
Step 2: Loading the Mall Customers Dataset
We will use the Mall_Customers.csv dataset. This dataset contains basic information about 200 mall customers:

CustomerID: A unique ID for each customer (we won't use this for clustering).
Gender: Male or Female.
Age: The customer's age in years.
Annual Income (k$): The customer's annual income in thousands of dollars.
Spending Score (1-100): A score assigned by the mall based on customer behavior and purchasing patterns (1 = very low spender, 100 = very high spender).
Let's read this file using Pandas and print its first 5 rows to see what it looks like. step 2

Step 3: Getting to Know Our Data (Exploratory Data Analysis)
Before building any Machine Learning model, we must explore the data to understand its shape, check for missing values, and look at general statistics. step 3

Check for Missing Values & Visualizing the Raw Data
Let's verify if there are any missing values that we need to clean. Then, we will create a scatter plot of Annual Income vs. Spending Score. This plot will show us how our customers are naturally distributed. jpg

What does the raw scatter plot show us? 🔍
Looking closely at the plot, we can see that the points form some visual clusters!

In the bottom-left: Low income, low spending.
In the top-left: Low income, high spending.
In the center: Average income, average spending.
In the bottom-right: High income, low spending.
In the top-right: High income, high spending.
This visual inspection suggests that grouping our customers into 5 clusters (
K
=
5
) makes a lot of sense. Let's see if our clustering algorithm finds exactly these groups!

Step 4: Preparing the Features & Scaling
To cluster our customers, we will use two primary features:

Annual Income (k$)
Spending Score (1-100)
Why do we need Feature Scaling? ⚖️
K-Means groups data points by calculating the straight-line (Euclidean) distance between them: 
d
(
p
,
q
)
=
(
p
1
−
q
1
)
2
+
(
p
2
−
q
2
)
2

If one feature has values between 1 and 100 (like Spending Score) and another has values in a much larger range, the larger feature will dominate the distance calculations.

By scaling the features using StandardScaler, we transform the data so that both features have a mean of 0 and a standard deviation of 1. This ensures they contribute equally to the distance measurements. step 

Step 5: How K-Means Works Step-by-Step 🚶‍♂️
Before we run the code, let's understand the simple story of K-Means:

Choose K: Decide how many groups you want (we choose 
K
=
5
).
Place Centroids: The algorithm places 5 starting "anchors" (called centroids) at random positions.
Assign Points: Every customer point is assigned to its nearest centroid.
Update Centroids: Each centroid moves to the exact center (average location) of all the points assigned to it.
Repeat: Repeat steps 3 and 4 until the centroids stop shifting. At this point, the algorithm has converged!
Let's initialize and run our K-Means model with 
K
=
5
 clusters. image 1

Step 6: Visualizing the Final Clusters 🎨
To see the clusters clearly, we want to plot them on a scatter plot, using a different color for each cluster. We also want to plot the centroids (centers of each cluster).

Since we scaled our features, the centroids are currently in scaled coordinates. We can use scaler.inverse_transform() to convert them back to the original values (Income and Spending Score) so they are easy to read!

image 6
Step 7: Interpreting the Customer Segments 📊
Now comes the most important part of Unsupervised Learning: understanding what our clusters mean. If you were a marketer at the mall, how would you treat these groups?

Looking at the scatter plot, we can describe the 5 segments:

High Income, High Spending (Cluster Target):
Premium Shoppers: High earners who love to spend. These are the goldmine for the mall. Target them with luxury offers, VIP events, and premium loyalty programs!
High Income, Low Spending (Cluster Careful):
Conservative Spenders: They have high earning power but spend conservatively. They might need targeted sales or value propositions to encourage them to buy.
Average Income, Average Spending (Cluster Standard):
Moderate Spenders: Middle class in both income and spending. They represent a steady, predictable customer base.
Low Income, High Spending (Cluster Careless):
Impulsive Buyers: They don't earn much but spend a lot. They might respond well to promotional discounts and eye-catching product displays.
Low Income, Low Spending (Cluster Frugal):
Budget Shoppers: Earn less and spend less. Highly price-sensitive and budget-conscious. Focus on cost-saving product lines for this segment.
Step 8: How do we choose K? The Elbow Method 📐
In this project, we chose 
K
=
5
 because we could easily plot the data in 2D and see the 5 groups. But what if we clustered using 10 features? We wouldn't be able to plot in 10 dimensions to see the groups. How do we choose 
K
 mathematically?

We use the Elbow Method:

We run K-Means multiple times, changing 
K
 from 1 to 10.
For each 
K
, we calculate Inertia (Within-Cluster Sum of Squares). Inertia measures how far away data points are from their nearest centroid.
Analogy: Think of Inertia as the "total walking distance" for customers to their closest coffee shop. As you open more shops (larger 
K
), the total walking distance (Inertia) will decrease.
We plot Inertia vs. 
K
. The plot looks like a bent arm. The "elbow" point is where the inertia stops dropping quickly. That point represents the optimal number of clusters!
image 3
Interpreting the Elbow Plot 🔍
Looking at the chart:

From 
K
=
1
 to 
K
=
5
, the Inertia drops very sharply (the walking distance decreases significantly as we add more coffee shops).
After 
K
=
5
, the line becomes flatter (adding more shops doesn't decrease walking distance by much, and is not worth the extra complexity/cost).
The "elbow" is clearly at 
K
=
5
, confirming that 5 is the mathematically optimal number of clusters.
Summary & Key Takeaways 📝
Unsupervised Learning is used when there are no target labels. We discover patterns without supervision.
Clustering groups similar data points together. K-Means is a centroid-based clustering algorithm.
Feature Scaling is essential because K-Means computes distances, and different scales will distort the clusters.
The Elbow Method helps identify the optimal number of clusters by tracking Inertia (Within-Cluster Sum of Squares) across different 
K
 values.
Day 19
20 July 2026
Introduction to Exploratory Data Analysis using Python
1. Introduction
Exploratory Data Analysis (EDA) is the process of analyzing and understanding a dataset using statistical techniques and visualizations. It helps to identify patterns, relationships, trends, missing values, and outliers in the data before applying machine learning algorithms.

EDA is an important step in Data Science and Machine Learning because it helps us understand the quality and structure of data.

2. Objectives of EDA
To understand the structure and properties of a dataset.
To identify missing and duplicate values.
To detect outliers and unusual observations.
To understand relationships between variables.
To find patterns and trends in data.
To prepare clean data for machine learning models.
3. Steps Involved in EDA
Data Collection: Collect data from CSV files, Excel files, databases, or other sources.

Data Loading: Load the dataset using Python libraries such as Pandas.

Data Inspection: Check the number of rows, columns, data types, and basic information.

Data Cleaning: Handle missing values, duplicate records, and incorrect data.

Statistical Analysis: Calculate mean, median, mode, standard deviation, minimum, and maximum values.

Data Visualization: Use graphs and charts to understand data patterns.

Correlation Analysis: Identify relationships between numerical variables.

4. Important Python Libraries for EDA
Library	Purpose
Pandas	Data manipulation and analysis
NumPy	Numerical calculations
Matplotlib	Data visualization
Seaborn	Statistical visualization
5. Important EDA Functions
Function	Description
head()	Displays first five rows
tail()	Displays last five rows
shape	Shows rows and columns
info()	Displays dataset information
describe()	Shows statistical summary
isnull().sum()	Counts missing values
duplicated().sum()	Counts duplicate rows
value_counts()	Counts unique values
corr()	Calculates correlation
drop_duplicates()	Removes duplicate rows
fillna()	Fills missing values
6. Types of Exploratory Data Analysis
Univariate Analysis
It involves analyzing a single variable to understand its distribution and characteristics.

Examples:

Histogram
Box plot
Count plot
Bivariate Analysis
It involves analyzing two variables to identify relationships between them.

Examples:

Scatter plot
Bar plot
Correlation between two variables
Multivariate Analysis
It involves analyzing three or more variables together to understand complex relationships.

Examples:

Heatmap
Pair plot
Multiple-variable comparison
7. Data Visualization Techniques
a) Histogram
Shows the frequency distribution of numerical data.

b) Box Plot
Helps identify outliers, median, and data spread.

c) Scatter Plot
Shows the relationship between two numerical variables.

d) Heatmap
Represents correlations between numerical variables using colours.

e) Bar Chart
Compares values across different categories.

8. Handling Missing Values
Missing values are data entries that are not available in a dataset.

Common methods:

dropna() – Removes rows containing missing values.
fillna() – Replaces missing values with suitable values.
Mean – Fills missing numerical values with the average.
Median – Fills missing values with the middle value.
Mode – Fills missing categorical values with the most frequent value.
9. Outlier Detection
Outliers are observations that are significantly different from other values in a dataset.
The Interquartile Range (IQR) method is commonly used to detect outliers.
IQR=Q3-Q1

Lower Limit = Q1 − 1.5 × IQR
Upper Limit = Q3 + 1.5 × IQR
Values outside these limits are considered potential outliers.
10. Correlation Analysis
Correlation measures the strength and direction of the relationship between two numerical variables.

Its value ranges from -1 to +1.

+1: Perfect positive correlation.
-1: Perfect negative correlation.
0: No linear correlation.
Day 20
21 July 2026
11. Applications of EDA
Customer behaviour analysis.
Sales and business forecasting.
Healthcare data analysis.
Fraud detection.
Student performance analysis.
Machine learning data preparation.
12. Python Implementation of Exploratory Data Analysis
Aim: To perform Exploratory Data Analysis on a dataset using Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn.

Program:
The following program creates a student performance dataset and performs data inspection, cleaning, statistical analysis, outlier detection, correlation analysis, and visualization.
eda 

image
Output:
image image image image image
13. Important Observations
The dataset contains student details such as age, marks, attendance, and department.
Missing values are identified and replaced with the mean.
Duplicate records are detected and removed.
Statistical functions provide information about the dataset.
Visualizations help identify patterns and relationships.
Correlation analysis shows the relationship between marks and attendance.
14. Advantages of EDA
Improves data understanding.
Helps in detecting errors and missing values.
Identifies important patterns and trends.
Makes data visualization easier.
Improves machine learning model preparation.
15. Conclusion
Exploratory Data Analysis was successfully performed using Python. Different statistical methods and visualization techniques were used to understand the dataset, identify missing values, remove duplicates, detect potential outliers, and analyze relationships between variables. EDA helps prepare high-quality data for further machine learning tasks.

Day 21
22 July 2026
Model Training in Machine Learning Using Python
1. Introduction
Model Training is the process of teaching a Machine Learning model to learn patterns and relationships from a given dataset. During training, the model uses input data to make predictions and adjusts its internal parameters to reduce errors.
The main goal of model training is to develop a model that can make accurate predictions on new and unseen data.

Example: If we provide a model with students' study hours and their marks, it can learn the relationship between study hours and marks and predict the marks of a new student.

2. Objectives of Model Training
To understand the working of machine learning models.
To train models using available datasets.
To learn patterns from training data.
To make predictions on new data.
To evaluate model performance.
To improve prediction accuracy.
3. Steps Involved in Model Training
1. Data Collection
Collect the required dataset.

2. Data Preprocessing
Clean and prepare the data.

3. Data Splitting
Divide data into training and testing sets.

4. Model Selection
Choose a suitable ML algorithm.

5. Model Training
Train the model using training data.

6. Model Evaluation
Check model performance on test data.

7. Prediction
Use the trained model for new data.

4. Important Concepts of Model Training
A. Training Dataset
The portion of data used to teach the machine learning model. The model learns patterns from this data.
B. Testing Dataset
The portion of data used to check how accurately the trained model performs on unseen data.
C. Validation Dataset
It is used to tune model settings and select the best model before final testing.
D. Model Selection
Choosing the appropriate algorithm according to the problem.

Examples:

Linear Regression
Logistic Regression
Decision Tree
Random Forest
Support Vector Machine (SVM)
K-Nearest Neighbors (KNN)
E. Model Fitting
The process of training the model using the fit() function.
F. Model Prediction
The process of predicting output using the trained model through the predict() function.
5. Types of Machine Learning Models
Type	Description	Example
Supervised Learning	Learns from labelled data	Linear Regression
Unsupervised Learning	Finds patterns in unlabelled data	K-Means
Reinforcement Learning	Learns through rewards and penalties	Game-playing AI
6. Train-Test Split
Train-test split divides the dataset into two parts.

Training data: Used to train the model.
Testing data: Used to evaluate the model.
A common ratio is:
80% Training Data
20% Testing Data
Python function:
train_test_split()
7. Important Python Libraries
Library	Purpose
Pandas	Data handling
NumPy	Numerical operations
Scikit-learn	Model training and evaluation
Matplotlib	Graph visualization
Seaborn	Statistical visualization
8. Model Evaluation Techniques
Model evaluation helps measure how well a machine learning model performs.

For Regression Models:
1. MAE (Mean Absolute Error): Measures the average absolute difference between actual and predicted values.
2. MSE (Mean Squared Error): Calculates the average squared prediction error.
3. RMSE (Root Mean Squared Error): Represents the square root of MSE.
4. R² Score: Measures how well the model explains variations in the target variable. A score closer to 1 generally indicates a better fit.
For Classification Models:
1. Accuracy
2. Precision
3. Recall
4. F1-Score
5. Confusion Matrix

9. Overfitting and Underfitting
Overfitting: When a model learns the training data too closely, including noise, and performs poorly on unseen data.
Underfitting: When a model fails to learn important patterns from the training data.

10. Important Terms in Model Training
Epoch: One complete pass through the entire training dataset.
Batch Size: Number of training samples processed at one time.
Learning Rate: Controls how much the model updates its parameters during training.
Loss Function: Measures the difference between actual and predicted outputs.
Optimizer: Updates model parameters to minimize the loss.
Hyperparameters: Settings that control the model training process.
Day 22
23 July 2026
11. Applications of Model Training
1. House price prediction.
2. Student performance prediction.
3. Weather forecasting.
4. Disease prediction.
5. Fraud detection.
6. Image and speech recognition.
7. Recommendation systems.

12. Python Implementation of Model Training
Aim: To implement a Machine Learning model using Python and train it using a dataset.
Algorithm Used: Linear Regression
Problem: Predict student marks based on the number of study hours.

Code:
image image
Output:
image
13. Advantages of Model Training
1. Helps machines learn from historical data.
2. Makes predictions on new data.
3. Automates decision-making processes.
4. Improves performance through training.
5. Supports data-driven decisions.

14. Conclusion
Machine Learning Model Training was successfully implemented using Python. A Linear Regression model was trained using student study hours and marks. The model was evaluated using different performance metrics and used to predict marks for new input data.

Day 23
24 July 2026
Customer Churn Prediction Using Machine Learning
1. Introduction
Customer Churn Prediction is a Machine Learning technique used to predict whether a customer will stop using a company's products or services.
Churn means when a customer leaves a company or cancels their subscription.
It helps businesses identify customers who may leave and take steps to retain them.
Example: A telecom company uses customer data such as monthly bills, contract type, internet services, and tenure to predict whether a customer will discontinue their connection.

2. Objectives
1. To understand customer behaviour.
2. To identify customers who may leave a company.
3. To analyze customer information and usage patterns.
4. To build a Machine Learning model for churn prediction.
5. To improve customer retention.
6. To help businesses make better decisions.

3. Working of Customer Churn Prediction
1. Customer Data Collection
Collect customer details and service information.

2. Data Preprocessing
Clean missing values and encode categorical data.

3. Data Splitting
Divide data into training and testing sets.

4. Model Training
Train a classification algorithm.

5. Model Evaluation
Check accuracy and other performance metrics.

6. Churn Prediction
Predict whether a customer will leave or stay.

4. Important Features Used
Feature	Description
Customer ID	Unique customer identification
Gender	Customer gender
Tenure	Duration of service usage
Monthly Charges	Monthly payment
Total Charges	Total amount paid
Contract	Type of subscription
Internet Service	Type of internet connection
Payment Method	Method of payment
Churn	Whether customer leaves or stays
5. Types of Customer Churn
1. Voluntary Churn: When customers willingly cancel their services.
2. Involuntary Churn: When customers leave due to reasons such as payment failure or service disconnection.

6. Machine Learning Algorithm Used
Customer churn prediction is a classification problem because the output contains two categories:

0 = Customer will stay.
1 = Customer will leave.
Common algorithms include:
Logistic Regression
Decision Tree
Random Forest
K-Nearest Neighbors (KNN)
Support Vector Machine (SVM)
It predicts the probability of a customer leaving based on the given input features.

7. Dataset Description
For this practical, we use a sample Telecom Customer dataset.
The dataset contains information about customers, their subscription plans, monthly charges, and churn status.
The target variable is Churn:

No (0): Customer stays with the company.
Yes (1): Customer leaves the company.
8. Data Preprocessing
Data preprocessing is required to prepare customer data for machine learning.

The following operations are performed:
1. Handle missing values.
2. Remove duplicate records.
3. Convert categorical values into numerical form using One-Hot Encoding.
4. Separate input features and target variable.
5. Split data into training and testing sets.
6. Scale numerical features where required.

9. Model Evaluation Metrics
Metric	Description
Accuracy	Overall correct predictions
Precision	Correct churn predictions among predicted churn customers
Recall	Correctly identified churn customers
F1-Score	Balance between precision and recall
Confusion Matrix	Shows correct and incorrect predictions
10. Python Implementation
Aim: To develop a Customer Churn Prediction model using Machine Learning and predict whether a customer will leave a company.

Code:
image image image
Output:
image
11. Advantages of Customer Churn Prediction
1. Helps businesses retain existing customers.
2. Reduces customer loss.
3. Improves customer satisfaction.
4. Helps identify customers at risk.
5. Supports better marketing strategies.
6. Increases business profitability.

12. Real-Life Applications
Telecommunication: Predicting customers who may cancel mobile connections.
Banking: Identifying customers who may close their accounts.
E-commerce: Predicting customers who may stop shopping.
OTT Platforms: Identifying users who may cancel subscriptions.
Insurance: Predicting policyholders who may not renew policies.
14. Conclusion
Customer Churn Prediction was successfully implemented using Python and Logistic Regression. The model was trained on customer-related information and evaluated using accuracy, precision, recall, F1-score, and a confusion matrix. It predicts whether a customer is likely to leave or continue using the company's services.


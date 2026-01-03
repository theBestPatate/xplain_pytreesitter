# module: The whole file is a module

# 1. Imports (import_statement, dotted_name, aliased_import)
import os.path
import numpy as np

# 2. From-Imports (import_from_statement, wildcard_import, relative_import)
from math import *
from ..parent import child
from __future__ import annotations

# 3. Legacy Statements (exec_statement, print_statement, chevron)
# These often require specific syntax to be recognized as "statements"
exec("1 + 1")
print >> sys.stderr, "hello"  # chevron + print_statement


# 4. Definitions (decorated_definition, function_definition, parameters)
@classmethod
def example_func(a: int, b=5):  # parameter, typed_parameter
    # 5. Simple Statements (return, pass, assert, raise)
    assert a is not None
    if a < 0:
        raise ValueError("Error")  # raise_statement
    return a + b


# 6. Classes (class_definition, type_parameter)
class Container[T]:
    # 7. Expressions (expression_list, assignment, named_expression)
    # expression_list is triggered by the multiple assignment
    x, y = 1, 2
    # named_expression (Walrus)
    if z := x + y:
        pass


# 8. Async & Await
async def async_ex():
    await example_func(1)


# 9. Collections (list, set, tuple, dictionary, pair)
my_list = [1, 2, 3]
my_set = {1, 2, 3}
my_tuple = (1, 2, 3)  # tuple_expression
my_dict = {"key": "value"}  # pair

# 10. Comprehensions (list_comprehension, for_in_clause, if_clause)
# lambda_within_for_in_clause: triggering by placing a lambda in the 'in' iterator
comp = [x for x in (lambda: [1, 2, 3])() if x > 1]

# 11. Conditionals (conditional_expression, if_statement, elif_clause, else_clause)
val = "yes" if True else "no"
if val == "yes":
    pass
elif val == "no":
    pass
else:
    pass

# 12. Pattern Matching (match_statement, case_clause, patterns)
match val:
    # union_pattern, as_pattern
    case "yes" | "maybe" as alias:
        pass
    # pattern (wildcard)
    case _:
        pass

# 13. Splats (list_splat_pattern, dictionary_splat_pattern)
# dictionary_splat: used in a call or dict literal
other_dict = {**my_dict}
# list_splat_pattern: used in assignment
first, *rest = [1, 2, 3]
# dictionary_splat_pattern: used in match
match my_dict:
    case {"key": v, **rest_dict}:
        pass

# 14. Modern Typing (type_alias_statement, union_type, splat_type)
type MyInt = int


# union_type (int | str)
def type_func(arg: int | str):
    pass


# splat_type (*args: *tuple)
def v_func(*args: *tuple[int, ...]):
    pass


# 16. Parenthesized List Splat
# This is a specific edge case for unpacking
[*[1, 2]]  # list_splat inside a list

# --- Literals & Basic Operators ---
a = 3.14  # float
b = False  # false
c = "helloworld"  # concatenated_string
d = "line1\nline2"  # escape_sequence
x = 1
x += 1  # augmented_assignment
y = -x  # unary_operator
z = not x  # not_operator
logic = True and False  # boolean_operator


# --- Control Flow & Statements ---
def flow_control():
    global a  # global_statement

    def inner():
        nonlocal a  # nonlocal_statement

    while True:  # while_statement
        break  # break_statement

    for i in range(1):  # for_statement
        continue  # continue_statement
    x = 2
    del x  # delete_statement
    exec("pass")  # exec_statement


# --- Functions & Argument Handling ---
# positional_separator (/), keyword_separator (*), typed_default_parameter
def complex_func(pos_only, /, standard, *args, kw_only, **kwargs):
    pass


def separator_demo(a, /, b, *, c=5):  # positional_separator, keyword_separator
    pass


def default_demo(x: int = 10):  # typed_default_parameter
    pass


# lambda_parameters
l = lambda param1, param2: param1 + param2


# parenthesized_list_splat
def splat_demo():
    items = [1, 2]
    print(*(items))  # parenthesized_list_splat (depending on parser nesting)


# --- Comprehensions & Generators ---
dict_comp = {k: v for k, v in [("a", 1)]}  # dictionary_comprehension
set_comp = {i for i in [1, 1, 2]}  # set_comprehension
gen_exp = (i for i in range(10))  # generator_expression


# --- Pattern Matching (Python 3.10+) ---
def match_demo(val):
    match val:
        case [1, 2]:
            pass  # list_pattern
        case (1, 2):
            pass  # tuple_pattern
        case Point(1, 2):
            pass  # class_pattern
        case Point(x=1):
            pass  # keyword_pattern
        case 1 + 2j:
            pass  # complex_pattern
        case {**rest}:
            pass  # dictionary_splat_pattern


# --- Modern Typing (Python 3.11/3.12) ---
import os


# member_type (attribute in a type context), generic_type, union_type
def typing_demo(path: os.PathLike, items: list[int], choice: int | str):
    pass


# constrained_type (Python 3.12 type parameter constraints)
def constrained_func[T: (int, str)](arg: T):
    pass


# splat_type (Variadic Generics)
def variadic_func(*args: *tuple[int, ...]):
    pass


# --- Strings & Interpolation ---
# interpolation, format_specifier, type_conversion
formatted = f"{a!r}"  # type_conversion
formatted_spec = f"{a:.2f}"  # format_specifier, interpolation

# --- Context Managers & Slices ---
# try_statement, finally_clause
try:
    pass
finally:
    pass  # finally_clause

# with_statement, with_clause, with_item
with open("test.txt") as f, open("test2.txt") as f2:  # with_clause contains the items
    pass  # with_item is 'open("test.txt") as f'

# slice
my_list = [1, 2, 3]
sub = my_list[1:2]  # slice


# yield
def generator():
    yield 1  # yield


# line_continuation

total = 1 + \
        2 # line_continuation
(x, y) = 2
from typing import Union

x: int | float = 2

s1 = "hello" "world"


# exec "print('hello')"
def func(name):
    pass
func(name="value")

type MyPath = os.PathLike

# Splatting a parenthesized expression inside a list
items = [*(1, 2, 3)]

def variadic[*Ts](*args: *Ts):
    pass
# Variable annotation
x: int | str = 10

# Parameter and return type
def func(val: float | None) -> int | None:
    return None
exec "won't work in python3"

2>3

try:
  print(x)
except:
  print("An exception occurred") 


try:
  print(x)
except Exception as e:
  print("An exception occurred") 

try:
    print("x")
except e:
    pass

2>1
a>2>3
a>2<3>a
((2,3))

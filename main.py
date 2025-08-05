# # 🧱 Primitive Data Types in Python
# # These are the most basic built-in types that hold simple values.
#
# # int	Integer numbers (whole numbeating-point numbers (decimals)	3.14, -0.001, 2.0
# # bool	Boolean values	True, False
# # str	String (text) values	"Hello", 'Python', "123"
# # NoneType	Represents the absence of a value	None
#
# # 🔹 Examples:
# x = 10          # int
# y = 3.14        # float
# name = "Romeo"  # str
# is_active = True | False  # bool
# nothing = None  # NoneType
#
#
# # 🧩 Complex (Non-Primitive) Data Types
# # These are used to store collections or more complex structures.
# #
# # Type	Description	Example
# # list	Ordered, mutable collection	[1, 2, 3], ["apple", "banana"]
# # tuple	Ordered, immutable collection	(1, 2, 3), ("a", "b")
# # set	Unordered, unique items	{1, 2, 3}, {"apple", "banana"}
# # dict	Key-value pairs	{"name": "Alice", "age": 25}
# # complex	Complex numbers	2 + 3j, -1j
# # frozenset	Immutable version of set	frozenset([1, 2, 3])
# # range	A range of numbers	range(1, 10)
#
# # 🔹 Examples:
# numbers = [1, 2, 3]              # list
# coordinates = (10.0, 20.0)       # tuple
# unique_items = {1, 2, 2, 3}      # set
# person = {"name": "Alice"}       # dict
# z = 2 + 3j                       # complex
# frozen = frozenset([1, 2, 3])    # frozenset
# r = range(5)                     # range
#
#
# # 🧠 Summary Table
# # Category	Data Types
# # Primitive	int, float, bool, str, NoneType
# # Complex	list, tuple, set, dict, complex, frozenset, range
# #-------------------------------------------------------------------------------
#
# #2nd Portation
# # 🔹 list
# # An ordered, mutable collection that can hold mixed types.
# numbers = [1, 2, 3]
#
# numbers.append(4)
# numbers.extend([5, 6])
# print(numbers)
# # ✅ Common Methods:
# # Method	Description	Example
# # append()	Add item at end	numbers.append(4) → [1, 2, 3, 4]
# # insert()	Insert at index	numbers.insert(1, 10) → [1, 10, 2, 3]
# # extend()	Add multiple values	numbers.extend([5, 6])
# # remove()	Remove by value	numbers.remove(2)
# # pop()	Remove last (or index)	numbers.pop() or numbers.pop(0)
# # clear()	Remove all items	numbers.clear()
# # sort()	Sort the list	numbers.sort()
# # reverse()	Reverse order	numbers.reverse()
#
# # 🔹 tuple
# # An ordered, immutable collection.
# coordinates = (10.0, 20.0)
# # ✅ Notes:
# # You cannot add or remove items (immutable).
# # Can access items like a list: coordinates[0]
# # You can convert to list, modify, then convert back.
#
# coordinates = list(coordinates)
# coordinates.append(30.0)
# coordinates = tuple(coordinates)
# # 🔹 set
# # An unordered, mutable collection of unique items.
# unique_items = {1, 2, 2, 3}  # Duplicate 2 is ignored
# # ✅ Common Methods:
# # Method	Description	Example
# # add()	Add item	unique_items.add(4)
# # remove()	Remove item (error if not found)	unique_items.remove(1)
# # discard()	Remove item (no error)	unique_items.discard(5)
# # pop()	Remove random item	unique_items.pop()
# # clear()	Remove all	unique_items.clear()
# # update()	Add multiple values	unique_items.update([5, 6])
#
# # 🔹 dict (dictionary)
# # A mutable collection of key-value pairs.
# person = {"name": "Alice", "age": 25}
#
# # ✅ Common Methods:
# # Method	Description	Example
# # get(key)	Get value	person.get("name")
# # update()	Add/update keys	person.update({"city": "Dhaka"})
# # pop(key)	Remove key-value	person.pop("age")
# # del	Delete key	del person["name"]
# # clear()	Remove all items	person.clear()
# # keys()	Get all keys	person.keys()
# # values()	Get all values	person.values()
# # items()	Get key-value pairs	person.items()
#
# # 🔹 complex
# # Used to represent complex numbers with real and imaginary parts.
#
# # z = 2 + 3j
# # ✅ Properties:
# # Property	Description	Example
# # real	Real part	z.real → 2.0
# # imag	Imaginary part	z.imag → 3.0
# # abs()	Magnitude	abs(z) → √(2² + 3²) = 3.605...
#
# # ❌ You can't add/remove like list or dict — it's a numeric type.
#
# # 🔹 frozenset
# # An immutable version of a set.
# frozen = frozenset([1, 2, 3])
#
# # ✅ Notes:
# # Like a set, but cannot add/remove items.
# #
# # Supports set operations like union, intersection.
#
# f1 = frozenset([1, 2])
# f2 = frozenset([2, 3])
# print(f1.union(f2))       # frozenset({1, 2, 3})
# print(f1.intersection(f2)) # frozenset({2})
#
# # 🔹 range
# # Represents a sequence of numbers.
# r = range(1, 5)  # 1, 2, 3, 4
# # ✅ Notes:
# # Immutable and often used in for loops.
# #
# # Convert to list: list(r) → [1, 2, 3, 4]
# #
# # Syntax: range(start, stop, step)
#
# #Short hand
# value_if_true if condition else value_if_false #Syntax
# age = 18
# status = "Adult" if age >= 18 else "Minor"
# print(status)  # Adult
# User Input
# age = int(input("Type your age: "))
# status = "Adult" if age >= 18 else "Minor"
# print(status)  # Adult

# square = lambda x: x * x
# print(square(5))  # 25

# add = lambda a, b: a + b
# print(add(3, 4))  # 7
add = lambda a, b: a + b
print(add(3, 4))  # 7

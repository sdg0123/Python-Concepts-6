a = ["student","college"]
b = ["student","college"]
print(id(a))
print(id(b))
print(a is b)
print(a is not b)


fruits = ["apple", "banana", "cherry", "banana"]
while "banana" in fruits:
 fruits.remove("banana")
print(fruits)


a = ["1", "2", "3", "4", "5"]
while "2" in a:
    a.remove("2")
print(a)
#17-misol
roy = ["apple", "pear", "grape", "plum"]
print(roy)
mevalar = list(filter(lambda el:  'a' in el, roy))
print(mevalar)

#18-misol
words = ["Ali", "vali", "Sardor", "john"]
result = list(filter(lambda x: x[0].isupper(), words))
print(result)

#19-misol
strings = ["123", "abc", "456", "78a"]
only_numbers = [s for s in strings if s.isdigit()]
print(only_numbers)

#20-misol
strings = ["", "hello", "", "world"]
non_empty = list(filter(lambda s: s != "", strings))
print(non_empty)

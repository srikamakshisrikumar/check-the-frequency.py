 # test dictionary
test_dict = {
    'a': 1,
    'b': 2,
    'c': 1,
    'd': 3,
    'e': 2,
    'f': 1
}

print("Original Dictionary:", test_dict)

# count frequency of values
freq = {}

for val in test_dict.values():
    freq[val] = freq.get(val, 0) + 1

print("Frequency of values:", freq)
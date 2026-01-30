# strings are scalar

text = "hello world"
print(text)

text = 'hello world 2' # single vs. double
print(text)

# printing the first o
print(text[4])

# printin the length of the text
print(len(text))

text = "Bob"
print(text[-3]) # for negatives, it counts backwards
# not possible to have print(text[3]), as 3 doesn't exist --> gives index error
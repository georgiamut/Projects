text = input("Enter a misxed-case name: ")
for x in text:
    if x.islower():
        lower = x.lower()
        print(lower, end="nice")
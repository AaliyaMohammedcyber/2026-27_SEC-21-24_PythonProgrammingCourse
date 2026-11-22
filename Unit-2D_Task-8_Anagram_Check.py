string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

if sorted(string1.lower()) == sorted(string2.lower()):
    print("Strings are Anagrams")
else:
    print("Strings are Not Anagrams")
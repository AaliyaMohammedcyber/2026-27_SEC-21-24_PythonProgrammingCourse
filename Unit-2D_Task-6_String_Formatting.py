name = input("Enter name: ")
age = int(input("Enter age: "))

print("\nUsing format()")
print("My name is {} and I am {} years old.".format(name, age))

print("\nUsing f-string")
print(f"My name is {name} and I am {age} years old.")

print("\nUsing % operator")
print("My name is %s and I am %d years old." % (name, age))
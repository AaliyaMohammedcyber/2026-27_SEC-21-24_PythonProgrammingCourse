s = {10, 20, 30, 40}

num = int(input("Enter element to search: "))

if num in s:
    print("Element found")
else:
    print("Element not found")

s.add(50)
print("After add:", s)

s.discard(20)
print("After discard:", s)

s.remove(30)
print("After remove:", s)
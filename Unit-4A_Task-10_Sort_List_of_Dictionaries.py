list_data = [
    {"name": "John", "marks": 25},
    {"name": "Alice", "marks": 30},
    {"name": "Bob", "marks": 20},
]   

list_sorted = sorted(list_data, key=lambda x: x["name"])
print("Names in ascending order:", [person["name"] for person in list_sorted])
list_sorted_desc = sorted(list_data, key=lambda x: x["name"], reverse=True)
print("Names in descending order:", [person["name"] for person in list_sorted_desc])
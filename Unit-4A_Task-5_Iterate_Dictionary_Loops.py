dict_data = {"math": 90, "science": 80, "english": 70}

print("keys:")
for key in dict_data.keys():
    print(key)

print("values:")
for value in dict_data.values():
    print(value)

print("items:")
for key, value in dict_data.items():
    print(key, ":", value)
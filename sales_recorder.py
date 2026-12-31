with open("sales.txt", "a") as file:
    file.write("Revenue: 1500\n")

with open("sales.txt", "r") as file:
    content = file.read()
    print(content)

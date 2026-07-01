name = input("Enter your name: ")
year = input("Enter birth year: ")
pet = input("Enter pet name: ")

words = [
    name,
    name + year,
    name + "123",
    pet + year,
    name + "@123",
    pet + "123"
]

with open("sample_wordlist.txt", "w") as f:
    for word in words:
        f.write(word + "\n")

print("Wordlist saved successfully.")

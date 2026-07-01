from zxcvbn import zxcvbn

password = input("Enter password: ")
result = zxcvbn(password)

levels = {
    0: "Very Weak",
    1: "Weak",
    2: "Medium",
    3: "Strong",
    4: "Very Strong"
}

print("Strength:", levels[result["score"]])

for s in result["feedback"]["suggestions"]:
    print("-", s)

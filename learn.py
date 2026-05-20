text = "A1B2CD4E5F6G7H8"
letters = text[0::2]
print("Letters:", letters)

numbers = text[1::2]
print("Numbers:", numbers)
print("Reverse Letters:", letters[::-1])
print("Reverse Full:", text[::-1])
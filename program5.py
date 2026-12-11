# Palindrome
# string
def is_palindrome(name):
    rev=""
    for char in name:
        rev=char+rev
    if rev==name:
        return True
    else:
        return False

if is_palindrome("Roshan"):
    print("Palindrome...")
else:
    print("Not Palindrome...")
# Palindrome
# For string
# def is_palindrome(name):
#     rev=""
#     for char in name:
#         rev=char+rev
#     if rev==name:
#         return True
#     else:
#         return False

# if is_palindrome("Roshan"):
#     print("Palindrome...")
# else:
#     print("Not Palindrome...")
# For integer -
def is_palindrome(num):
    origin=num
    rev=0
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num //=10
    if origin==rev:
        return f"Palindrome..."
    else:
        return f"Not Palindrome..."
print(is_palindrome(5554))
# Finished.
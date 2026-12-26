# Frequency Counter-
def freq_count(name):
    seen={}
    for ch in name:
        if ch in seen:
            seen[ch] += 1
        else:
            seen[ch] = 1
    return seen
name=input("Enter Your Name:")
print(freq_count(name))
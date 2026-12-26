# Frequency Counter-
def freq_count(name):
    seen={}
    for ch in name:
        if ch in seen:
            seen[ch] += 1
        else:
            seen[ch] = 1
    for i in range(26):
        ch=chr(ord("a")+i)
        if ch in seen:
            print(f"{ch}:{seen[ch]}")
name=input("Enter Your Name:").lower()
freq_count(name)
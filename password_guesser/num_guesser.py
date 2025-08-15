low = 0
high = 100

print("Think of a number between 0 and 100 (inclusive).")
input("Press Enter when ready...")

while low <= high:
    guess = (low + high) // 2
    print(f"My guess is: {guess}")
    feedback = input("Is it correct (c), too low (l), or too high (h)? ").lower()

    if feedback == "c":
        print("Yay! I found your number!")
        break
    elif feedback == "l":
        low = guess + 1
    elif feedback == "h":
        high = guess - 1
    else:
        print("Please enter c, l, or h only.")



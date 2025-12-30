def is_power_of_8(n: int) -> bool:
    if n <= 0:
        return False
    while n % 8 == 0:
        n //= 8
    return n == 1

if __name__ == "__main__":
    try:
        s = input("Enter an integer: ").strip()
        n = int(s)
    except Exception:
        print("Invalid input — please enter a valid integer.")
    else:
        if is_power_of_8(n):
            print(f"{n} is a power of 8.")
        else:
            print(f"{n} is NOT a power of 8.")

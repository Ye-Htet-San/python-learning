def print_pyramid(n):
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))

def main():
    height = int(input("Enter the height of the pyramid: "))
    print_pyramid(height)

if __name__ == "__main__":
    main()

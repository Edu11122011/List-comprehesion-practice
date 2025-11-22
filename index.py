# Example: Using list comprehension to get squares of even numbers from 0 to 19

def main():
    # List comprehension: square each even number
    result = [x**2 for x in range(20) if x % 2 == 0]

    # Print the result
    print("Squares of even numbers from 0 to 19:")
    print(result)

if __name__ == "__main__":
    main()
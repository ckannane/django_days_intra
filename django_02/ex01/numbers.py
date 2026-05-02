
def main():
    try:
        with open("numbers.txt","r") as file:
            content = file.read()

            numbers = content.split(",")

            for number in numbers:
                print(number)
    except FileNotFoundError:
        print("nop")

if __name__ == "__main__":
    main()
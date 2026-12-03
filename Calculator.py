import math


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number.")


while True:

    first_num = get_number("Enter First Number: ")
    second_num = get_number("Enter Second Number: ")

    while True:

        print("""
Choose Arithmetic Operation:

(A) Addition
(B) Subtraction
(C) Multiplication
(D) Division
(E) Square Root
(F) Percentage
(X) Change Numbers
(Q) Exit
""")

        choice = input("Enter your choice: ").upper()


        if choice == "A":
            print("Addition =", first_num + second_num)


        elif choice == "B":
            print("Subtraction =", first_num - second_num)


        elif choice == "C":
            print("Multiplication =", first_num * second_num)


        elif choice == "D":
            if second_num == 0:
                print("Cannot divide by zero.")
            else:
                print("Division =", first_num / second_num)


        elif choice == "E":

            num = input(
                "Square root of which number? (1 = First, 2 = Second): "
            )

            if num == "1":
                if first_num >= 0:
                    print("Square Root =", math.sqrt(first_num))
                else:
                    print("Cannot find square root of negative number.")

            elif num == "2":
                if second_num >= 0:
                    print("Square Root =", math.sqrt(second_num))
                else:
                    print("Cannot find square root of negative number.")

            else:
                print("Invalid choice.")


        elif choice == "F":
            print(
                f"{first_num}% of {second_num} =",
                (first_num / 100) * second_num
            )


        elif choice == "X":
            break


        elif choice == "Q":
            print("Thank you for using Calculator!")
            exit()


        else:
            print("Invalid option.")


        again = input(
            "\nDo you want another operation with same numbers? (Y/N): "
        ).upper()


        if again != "Y":
            break


    new_numbers = input(
        "\nDo you want to enter new numbers? (Y/N): "
    ).upper()


    if new_numbers != "Y":
        print("Thank you for using Calculator!")
        break

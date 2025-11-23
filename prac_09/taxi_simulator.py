"""
Lucas Dummett
Estimate: 1 Hour
Actual:
"""


def main():
    print("Lets drive!")
    display_menu()
    choice = input(">>> ")
    while choice != "":
        if choice == "d":
            print("test")


def display_menu():
    print("q)uit, c)hoose taxi, d)rive")


main()

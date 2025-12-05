"""Create a list of six integers: [10, 20, 30, 40, 50, 60].
Using only slicing and concatenation (no loops),
construct a new list containing the middle four numbers."""
import sys


def main():

    numbers = [10, 20, 30, 40, 50, 60]

#new list containing the middle four numbers
    new_list = numbers[1:5]
    print(new_list)

    return 0


if __name__ == '__main__':
    sys.exit(main())
def bubble_sort(self, number):
    pass
if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ")))
    sorted_numbers = bubble_sort(numbers)
    print("Sorted numbers:", sorted_numbers)
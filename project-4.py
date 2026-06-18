print("===== Data Analyzer Program =====")

data = []

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def statistics(lst):
    return min(lst), max(lst), sum(lst), sum(lst)/len(lst)

while True:

    print("\n1. Input Data")
    print("2. Display Summary")
    print("3. Calculate Factorial")
    print("4. Filter Data")
    print("5. Sort Data")
    print("6. Dataset Statistics")
    print("7. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        values = input("Enter numbers separated by space: ")
        data = list(map(int, values.split()))
        print("Data Saved Successfully!")

    elif choice == 2:
        if not data:
            print("No Data Available!")
        else:
            print("\nData Summary")
            print("Length :", len(data))
            print("Minimum :", min(data))
            print("Maximum :", max(data))
            print("Sum :", sum(data))
            print("Average :", round(sum(data)/len(data), 2))

    elif choice == 3:
        num = int(input("Enter Number: "))
        print("Factorial =", factorial(num))

    elif choice == 4:
        limit = int(input("Enter Threshold Value: "))
        result = list(filter(lambda x: x >= limit, data))
        print("Filtered Data :", result)

    elif choice == 5:
        print("1. Ascending")
        print("2. Descending")
        opt = int(input("Enter Option: "))

        if opt == 1:
            print("Sorted Data :", sorted(data))
        else:
            print("Sorted Data :", sorted(data, reverse=True))

    elif choice == 6:
        if not data:
            print("No Data Available!")
        else:
            mn, mx, total, avg = statistics(data)

            print("\nDataset Statistics")
            print("Minimum =", mn)
            print("Maximum =", mx)
            print("Total =", total)
            print("Average =", round(avg, 2))

    elif choice == 7:
        print("Program Closed Successfully!")
        break

    else:
        print("Invalid Choice!")
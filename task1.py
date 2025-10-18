def divide_and_conquer_min_max(array):
    if len(array) == 1:
        return array[0], array[0]

    mid = len(array) // 2

    left_min, left_max = divide_and_conquer_min_max(array[:mid])
    right_min, right_max = divide_and_conquer_min_max(array[mid:])

    return min(left_min, right_min), max(left_max, right_max)


def main():
    array = [34, 2, 56, 23, 89, 3, 67, 45, 90, 12, 99, 5]
    minimum, maximum = divide_and_conquer_min_max(array)
    print(f"Minimum: {minimum}, Maximum: {maximum}")


if __name__ == "__main__":
    main()

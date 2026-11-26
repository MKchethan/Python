import multiprocessing


def calc_square(numbers, result, v):
    v.value = 5.67
    for idx, n in enumerate(numbers):
        result[idx] = n * n


if __name__ == "__main__":
    numbers = [2, 3, 5]
    result = multiprocessing.Array('i', 3)
    v = multiprocessing.Value('d', 0.0)
    p = multiprocessing.Process(target=calc_square, args=(numbers, result, v))

    p.start()
    p.join()

    # Defining the value v in the parent process and passing that value to a child memory
    print(v.value)

    # Prints the result outside the process since we are sharing the result array in the process,
    print(result[:])

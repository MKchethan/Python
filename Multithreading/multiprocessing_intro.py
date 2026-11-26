import time
import multiprocessing

square_result = []


def calc_square(numbers):
    global square_result
    for n in numbers:
        str(n * n)
        square_result.append(str(n * n))
    print('square result inside the process ' + str(square_result))


def calc_cube(numbers):
    for n in numbers:
        print('cube ' + str(n * n * n))


if __name__ == "__main__":
    arr = [2, 3, 8]
    p1 = multiprocessing.Process(target=calc_square, args=(arr,))
    p2 = multiprocessing.Process(target=calc_cube, args=(arr,))

    t = time.time()
    p1.start()
    p2.start()

    p1.join()
    p2.join()
    print("square_result outside the proccess:", square_result)
    # it will be empty since outside the process address will be different

    print("done in : ", time.time() - t)

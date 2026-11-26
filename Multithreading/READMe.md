```bash
Multiprocessing and Multitasking both are the ways to achieve multitasking 
```

```bash
1. Multithreading vs Multiprocessing
```
Multithreading: Multiple threads run within the same process and share the same memory space.

Multiprocessing: Multiple independent processes run separately. Each process has its own memory space.

```bash
Multithreading -> One Process -> Thread 1(squares) -> Thread 2 (cubes)
Multiprocessing -> Two Process -> Process 1(Square) -> Process 2 (Cubes)
```

For example, imagine If our framework needs to test 20 model APIs.

Without multithreading:
- API 1 → wait for response.
- API 2 → wait for response.
- API 3 → wait for response.
- Continue until API 20.

With multithreading:
- Thread 1 → API 1.
- Thread 2 → API 2.
- Thread 3 → API 3.
- Multiple API requests can be in progress simultaneously.

This is why multithreading is useful for API testing.


```bash
The benefit of the multiprocessing is that the error or memory leak in one process wont hurt the execution of other process
```


 
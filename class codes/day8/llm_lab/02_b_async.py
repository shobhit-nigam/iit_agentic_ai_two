import asyncio
import time

# Sequential task
def sequential_task(name, seconds):
    for i in range(seconds, 0, -1):
        print(f"{name} will end in {i} seconds")
        time.sleep(1)

    print(f"{name} completed!")


# Asynchronous task
async def async_task(name, seconds):
    for i in range(seconds, 0, -1):
        print(f"{name} will end in {i} seconds")
        await asyncio.sleep(1)

    print(f"{name} completed!")


# Sequential execution
def sequential_main():
    print("\n--- SEQUENTIAL EXECUTION ---\n")

    start = time.perf_counter()

    sequential_task("Task 1", 9)
    sequential_task("Task 2", 6)
    sequential_task("Task 3", 3)

    print(f"\nTotal execution time: {time.perf_counter() - start:.2f}s")


# Asynchronous execution
async def async_main():
    print("\n--- ASYNCHRONOUS EXECUTION ---\n")

    start = time.perf_counter()

    await asyncio.gather(
        async_task("Task 1", 9),
        async_task("Task 2", 6),
        async_task("Task 3", 3)
    )

    print(f"\nTotal execution time: {time.perf_counter() - start:.2f}s")


# Execute both approaches
sequential_main()
asyncio.run(async_main())
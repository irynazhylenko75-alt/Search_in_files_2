
import threading
import time

files = ["file1.txt", "file2.txt", "file3.txt"]

search_text = "artificial intelligence"



def search_files(filename):
    count = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            count += line.count(search_text)

    return count


# Sequential search
start = time.perf_counter()

sequential_results = {}

for filename in files:
    sequential_results[filename] = search_files(filename)

sequential_time = time.perf_counter() - start

print("=Sequential Search=")

for filename, count in sequential_results.items():
    print(f"{filename}: found {count} coincidences")

print(f"Performance time: {sequential_time:.4f} seconds")


# Multithreaded search

thread_results = {}
threads = []


def search_thread(filename):
    thread_results[filename] = search_files(filename)


start = time.perf_counter()

for filename in files:
    thread = threading.Thread(
        target=search_thread,
        args=(filename,)
    )

    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

thread_time = time.perf_counter() - start

print("\n=Multithreaded Search=")

for filename, count in thread_results.items():
    print(f"{filename}: found {count} coincidences")

print(f"Performance time: {thread_time:.4f} seconds")


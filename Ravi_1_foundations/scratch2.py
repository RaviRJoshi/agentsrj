import asyncio
import time

async def fetch_data(source, delay):
    print(f"Fetching from {source}...")
    # Simulates a non-blocking network request
    await asyncio.sleep(delay)
    print(f"Done fetching from {source}!")
    return f"{source} data"

async def main():
    start = time.perf_counter()
    
    # Run coroutines concurrently
    results = await asyncio.gather(
        fetch_data("API_1", 7),
        fetch_data("API_2", 6),
        fetch_data("API_3", 5),
        fetch_data("API_4", 4)
    )
    
    elapsed = time.perf_counter() - start
    print(f"Results: {results} in {elapsed:.2f} seconds")

# Starts the event loop and runs main()
asyncio.run(main())

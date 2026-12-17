import numpy as np


def run_lab():
    print("=" * 48)
    print("SCIENTIFIC DATA PROCESSING TOOL".center(48))
    print("=" * 48)

    count = int(input("\nHow many readings do you want to enter? "))

    samples = []
    for index in range(1, count + 1):
        value = float(input(f"Enter reading {index}: "))
        samples.append(value)

    readings = np.array(samples, dtype=np.float64)
    baseline = np.zeros(count, dtype=np.float64)

    print("\n--- Array Details ---")
    print(f"Original Readings : {readings}")
    print(f"Dimensions (ndim) : {readings.ndim}")
    print(f"Shape             : {readings.shape}")
    print(f"Total Items (size): {readings.size}")
    print(f"Data Type (dtype) : {readings.dtype}")
    print(f"Baseline (Zeros)  : {baseline}")

    print("\n--- Adjust Readings ---")
    offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
    factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

    shifted = readings + offset
    scaled = readings * factor

    print("\n--- Adjusted Arrays ---")
    print(f"After adding {offset:<4} : {shifted}")
    print(f"After multiplying by {factor}: {scaled}")


if __name__ == "__main__":
    run_lab()
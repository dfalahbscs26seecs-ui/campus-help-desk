def get_positive_number(prompt, is_int=False):
    while True:
        try:
            value = int(input(prompt)) if is_int else float(input(prompt))
            if value <= 0:
                print("Error: Value must be greater than zero. Try again.")
            else:
                return value
        except ValueError:
            print("Error: Please enter a valid number.")


def main():
    print("=== Lab Backup Estimator ===")
    num_files = get_positive_number("Enter number of files: ", is_int=True)

    total_mb = 0.0
    for i in range(1, num_files + 1):
        size_mb = get_positive_number(f"Enter size of file {i} (MB): ")
        total_mb += size_mb

    available_gb = get_positive_number("Enter available storage (GB): ")
    speed_mbps = get_positive_number("Enter transfer speed (Mbps): ")

    available_mb = available_gb * 1024
    estimated_seconds = (total_mb * 8) / speed_mbps
    remaining_mb = available_mb - total_mb
    usage_percent = (total_mb / available_mb) * 100

    print("\n--- Results ---")
    print(f"Total backup size: {total_mb:.2f} MB ({total_mb / 1024:.2f} GB)")
    print(f"Available storage: {available_mb:.2f} MB ({available_gb:.2f} GB)")
    print(f"Storage used: {usage_percent:.1f}%")
    print(f"Estimated time: {estimated_seconds:.2f} seconds ({estimated_seconds / 60:.2f} minutes)")

    if total_mb <= available_mb:
        print(f"Status: FITS. Remaining space: {remaining_mb:.2f} MB ({remaining_mb / 1024:.2f} GB)")
        if usage_percent >= 80:
            print("WARNING: Low storage space (80% or more used). Consider freeing up space.")
    else:
        print(f"Status: DOES NOT FIT. Shortage: {abs(remaining_mb):.2f} MB ({abs(remaining_mb) / 1024:.2f} GB)")


if __name__ == "__main__":
    main()
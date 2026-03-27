def compute_average(filename):
    total = 0
    count = 0
    skipped_lines = 0

    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    num = float(line.strip())
                    total += num
                    count += 1
                except ValueError:
                    # Ignore invalid lines
                    skipped_lines += 1
                    continue

        if count == 0:
            return "Error: No valid numbers in file"

        return total / count

    except FileNotFoundError:
        return "Error: File not found"

    except Exception:
        return "Error: Something went wrong"

    finally:
        # Optional logging
        print("Operation Completed!")
    
print(compute_average("data.txt"))
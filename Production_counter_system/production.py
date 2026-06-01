import random
target_units = int(input("Enter target units: "))
workers = int(input("Enter workers per shift: "))
defect_rate = float(input("Enter defect rate (%): "))
total_produced = 0

for shift in range(1, 4):
    shift_produced = 0
    defects = 0
    print(f"\n--- Shift {shift} ---")
    for cycle in range(1, 21):

        if total_produced >= target_units:
            break

        if random.randint(1, 100) <= defect_rate:
            defects += 1
            continue

        shift_produced += 1
        total_produced += 1

    productivity = shift_produced / workers

    print("Items Produced :", shift_produced)
    print("Defects        :", defects)
    print("Productivity   :", round(productivity, 2))

    if total_produced >= target_units:
        print("\nTarget Reached. Stopping Production.")
        break

print("\nTotal Production:", total_produced)
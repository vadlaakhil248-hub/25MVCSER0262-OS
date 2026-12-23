# FCFS CPU Scheduling Algorithm

processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

# Sort processes according to Arrival Time
processes.sort(key=lambda x: x[1])

current_time = 0
total_wt = 0
total_tat = 0

print("FCFS CPU SCHEDULING")
print("-" * 65)
print(f"{'PID':<8}{'AT':<8}{'BT':<8}{'PR':<8}{'CT':<8}{'WT':<8}{'TAT':<8}")

for p in processes:
    pid, at, bt, pr = p

    # Calculate Completion Time
    if current_time < at:
        current_time = at

    current_time += bt
    ct = current_time

    # Calculate Turnaround Time and Waiting Time
    tat = ct - at
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(f"{pid:<8}{at:<8}{bt:<8}{pr:<8}{ct:<8}{wt:<8}{tat:<8}")

# Calculate averages
n = len(processes)

avg_wt = total_wt / n
avg_tat = total_tat / n

print("-" * 65)
print("Average Waiting Time:", round(avg_wt, 2))
print("Average Turnaround Time:", round(avg_tat, 2))
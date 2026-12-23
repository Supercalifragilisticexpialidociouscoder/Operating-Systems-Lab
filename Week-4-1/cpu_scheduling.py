"""
OS Lab - Week 4(1) : CPU Scheduling Algorithms
Simulates FCFS, SJF (non-preemptive), Round Robin and Priority (non-preemptive)
scheduling. For each algorithm it prints a Gantt chart and a table with
Completion Time (CT), Turnaround Time (TAT = CT - AT) and Waiting Time
(WT = TAT - BT), then compares the averages of all four algorithms.
"""

# (process id, arrival time, burst time, priority)  - lower number = higher priority
PROCESSES = [
    ("P1", 0, 7, 3),
    ("P2", 2, 4, 1),
    ("P3", 3, 9, 4),
    ("P4", 5, 2, 2),
    ("P5", 6, 5, 5),
]
QUANTUM = 3


def fcfs(procs):
    """First Come First Served - run in order of arrival."""
    time, gantt = 0, []
    for pid, at, bt, _ in sorted(procs, key=lambda p: p[1]):
        if time < at:                          # CPU idle until process arrives
            gantt.append(("idle", time, at))
            time = at
        gantt.append((pid, time, time + bt))
        time += bt
    return gantt


def non_preemptive(procs, key):
    """Common logic for SJF and Priority: pick the best ready process each time."""
    time, gantt, waiting = 0, [], list(procs)
    while waiting:
        ready = [p for p in waiting if p[1] <= time]
        if not ready:                          # nothing has arrived yet
            nxt = min(p[1] for p in waiting)
            gantt.append(("idle", time, nxt))
            time = nxt
            continue
        p = min(ready, key=key)
        gantt.append((p[0], time, time + p[2]))
        time += p[2]
        waiting.remove(p)
    return gantt


def sjf(procs):
    """Shortest Job First - smallest burst time first (ties: earlier arrival)."""
    return non_preemptive(procs, key=lambda p: (p[2], p[1]))


def priority(procs):
    """Priority scheduling - smallest priority number first (ties: earlier arrival)."""
    return non_preemptive(procs, key=lambda p: (p[3], p[1]))


def round_robin(procs, q):
    """Round Robin - each process gets at most q time units, then goes to the back."""
    arrival = sorted(procs, key=lambda p: p[1])
    left = {p[0]: p[2] for p in procs}
    time, gantt, queue, i = 0, [], [], 0
    while i < len(arrival) or queue:
        while i < len(arrival) and arrival[i][1] <= time:   # add new arrivals
            queue.append(arrival[i][0]); i += 1
        if not queue:
            gantt.append(("idle", time, arrival[i][1]))
            time = arrival[i][1]
            continue
        pid = queue.pop(0)
        run = min(q, left[pid])
        gantt.append((pid, time, time + run))
        time += run
        left[pid] -= run
        while i < len(arrival) and arrival[i][1] <= time:   # arrivals during the slice
            queue.append(arrival[i][0]); i += 1
        if left[pid] > 0:
            queue.append(pid)                               # not finished: back of queue
    return gantt


def print_gantt(gantt):
    bar, times = "|", "0"
    for pid, start, end in gantt:
        width = max(len(pid), (end - start) * 2) + 2
        bar += pid.center(width) + "|"
        times += str(end).rjust(width + 1)
    print(" Gantt chart:")
    print(" " + bar)
    print(" " + times)


def report(name, procs, gantt):
    completion = {}
    for pid, _, end in gantt:
        completion[pid] = end                  # last slice = completion time
    print("=" * 60)
    print(f" {name}")
    print("=" * 60)
    print_gantt(gantt)
    print(f"\n {'PID':<5}{'AT':>4}{'BT':>4}{'PR':>4}{'CT':>6}{'TAT':>6}{'WT':>6}")
    tot_tat = tot_wt = 0
    for pid, at, bt, pr in procs:
        ct = completion[pid]
        tat = ct - at
        wt = tat - bt
        tot_tat += tat
        tot_wt += wt
        print(f" {pid:<5}{at:>4}{bt:>4}{pr:>4}{ct:>6}{tat:>6}{wt:>6}")
    n = len(procs)
    print(f" Average TAT = {tot_tat / n:.2f}    Average WT = {tot_wt / n:.2f}\n")
    return tot_tat / n, tot_wt / n


def main():
    results = {
        "FCFS": report("FIRST COME FIRST SERVED (FCFS)", PROCESSES, fcfs(PROCESSES)),
        "SJF": report("SHORTEST JOB FIRST (Non-preemptive)", PROCESSES, sjf(PROCESSES)),
        f"Round Robin (q={QUANTUM})": report(f"ROUND ROBIN (Time quantum = {QUANTUM})",
                                             PROCESSES, round_robin(PROCESSES, QUANTUM)),
        "Priority": report("PRIORITY (Non-preemptive, 1 = highest)", PROCESSES,
                           priority(PROCESSES)),
    }
    print("=" * 60)
    print(" COMPARISON")
    print("=" * 60)
    print(f" {'Algorithm':<22}{'Avg TAT':>10}{'Avg WT':>10}")
    for algo, (tat, wt) in results.items():
        print(f" {algo:<22}{tat:>10.2f}{wt:>10.2f}")
    best = min(results, key=lambda a: results[a][1])
    print(f"\n Lowest average waiting time: {best}")


if __name__ == "__main__":
    main()

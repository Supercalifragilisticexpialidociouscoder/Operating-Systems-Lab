# Week 4(1) - CPU Scheduling Algorithms

**Aim:** Simulate the CPU scheduling algorithms FCFS, SJF, Round Robin and Priority, and calculate the waiting time and turnaround time of each process.

## Files

- [`cpu_scheduling.py`](cpu_scheduling.py)

## Output

**FCFS and SJF**

![FCFS and SJF](output/output_1.png)

**Round Robin, Priority and comparison**

![Round Robin, Priority and comparison](output/output_2.png)

## Observation

- FCFS runs processes in arrival order, so the short job P4 waits behind the long job P3 (WT 15).
- SJF picks the shortest ready job each time, giving the lowest average waiting time (6.20) and turnaround time (11.60).
- Priority runs the most important ready job first (P2, then P4), so low-priority P5 waits the longest.
- Round Robin (quantum 3) shares the CPU fairly, but the frequent switching raises the average waiting time (12.40). It suits interactive systems rather than batch jobs.

# CPU Scheduling Algorithm Simulator

A comprehensive CPU scheduling simulator that implements and compares various scheduling algorithms used in operating systems.

## Features

- **5 Scheduling Algorithms:**
  - FCFS (First Come First Serve)
  - SJF (Shortest Job First - Non-preemptive)
  - SRT (Shortest Remaining Time - Preemptive)
  - RR (Round Robin with configurable quantum)
  - MLFQ (Multilevel Feedback Queue with aging)

- **Visualization:**
  - ASCII Gantt charts for process execution timeline
  - Detailed metrics table for each process
  - Average performance metrics

- **Input Methods:**
  - Manual console input
  - CSV file input

- **Metrics Calculated:**
  - Waiting Time
  - Turnaround Time
  - Response Time
  - Average values for all metrics

## How to Use

### Running the Simulator

```bash
python3 scheduler.py
```

### Running GUI Version (Optional)

```bash
python3 gui_scheduler.py
```

### Input Process Data

**Method 1: Manual Input**
- Select option 1 from input menu
- Enter number of processes
- For each process, provide:
  - Process ID (or press Enter for auto-generated)
  - Arrival Time
  - Burst Time
  - Priority (optional)

**Method 2: CSV File**
- Select option 2 from input menu
- Provide CSV filename (e.g., `sample_processes.csv`)
- CSV format:
```csv
pid,arrival_time,burst_time,priority
P1,0,5,0
P2,1,3,0
P3,2,8,0
P4,3,6,0
```

### Selecting an Algorithm

Choose from the menu:
1. **FCFS** - Processes executed in arrival order
2. **SJF** - Shortest burst time first (non-preemptive)
3. **SRT** - Shortest remaining time (preemptive)
4. **RR** - Time-sliced execution (you'll be asked for quantum)
5. **MLFQ** - Multi-level queues with feedback

## Testing with Sample Scenario

The project includes `sample_processes.csv` with the example from requirements:

**Processes:**
- P1: Arrival=0, Burst=5
- P2: Arrival=1, Burst=3
- P3: Arrival=2, Burst=8
- P4: Arrival=3, Burst=6

**To test:**
1. Run `python3 scheduler.py`
2. Select option 2 (Load from CSV)
3. Enter filename: `sample_processes.csv`
4. Choose algorithm or compare all

## Project Structure

```
CPU-Scheduler/
├── scheduler.py              # Main scheduler logic CLI
├── scheduler_gui.py          # GUI 
├── gui_adapters.py           # function to adapt CLI to GUI 
├── process.py                # Process class definition
├── algorithms/
│   ├── __init__.py
│   ├── fcfs.py              # FCFS algorithm
│   ├── sjf.py               # SJF algorithm
│   ├── srt.py               # SRT algorithm
│   ├── rr.py                # Round Robin algorithm
│   └── mlfq.py              # MLFQ algorithm
├── utils/
│   ├── __init__.py
│   ├── gantt.py             # Gantt chart visualization
│   ├── metrics.py           # Metrics calculation
│   └── input_handler.py     # Input handling
├── sample_processes.csv      # Sample input data
└── README.md                 # This file
```

## Algorithm Details

### FCFS (First Come First Serve)
- Non-preemptive
- Processes executed in order of arrival
- Simple but can cause convoy effect

### SJF (Shortest Job First)
- Non-preemptive
- Selects process with shortest burst time
- Minimizes average waiting time
- Can cause starvation of long processes

### SRT (Shortest Remaining Time)
- Preemptive version of SJF
- Process with shortest remaining time gets CPU
- Better average waiting time than SJF
- More context switches

### Round Robin (RR)
- Preemptive with fixed time quantum
- Fair allocation of CPU time
- Good response time
- Performance depends on quantum size

### MLFQ (Multilevel Feedback Queue)
- 3 priority queues with quantums: [2, 4, 8]
- New processes start at highest priority
- Processes demoted if they use full quantum
- Aging mechanism prevents starvation
- Balances turnaround and response time

## Key Concepts

**Metrics Explained:**
- **Waiting Time**: Time process spends waiting in ready queue
- **Turnaround Time**: Total time from arrival to completion
- **Response Time**: Time from arrival to first execution

**Formulas:**
- Turnaround Time = Completion Time - Arrival Time
- Waiting Time = Turnaround Time - Burst Time
- Response Time = First Execution Time - Arrival Time

## Customization

### Modify MLFQ Queues
In `scheduler.py`, line ~105, change:
```python
scheduled_procs, timeline = mlfq_schedule(processes, [2, 4, 8])
```
Adjust the array `[2, 4, 8]` for different queue quantums.

### Change Aging Threshold
In `algorithms/mlfq.py`, modify the function call:
```python
def mlfq_schedule(processes, quantums=[2, 4, 8], aging_threshold=10)
```

## 📝 Creating Custom Test Cases

Create a CSV file with your test data:
```csv
pid,arrival_time,burst_time,priority
P1,0,10,1
P2,2,5,2
P3,4,8,1
```

Then load it when running the simulator.
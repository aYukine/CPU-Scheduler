import copy
from collections import deque
from utils.gantt import create_timeline_entry


def round_robin_schedule(processes, time_quantum=2):
    procs = [copy.deepcopy(p) for p in processes]
    timeline = []
    current_time = 0
    ready_queue = deque()
    completed = []
    
    # Sort by arrival time
    procs.sort(key=lambda p: p.arrival_time)
    
    process_idx = 0
    
    while len(completed) < len(procs):
        # Add newly arrived processes to ready queue
        while process_idx < len(procs) and procs[process_idx].arrival_time <= current_time:
            ready_queue.append(procs[process_idx])
            process_idx += 1
        
        if not ready_queue:
            # CPU idle - jump to next arrival
            if process_idx < len(procs):
                current_time = procs[process_idx].arrival_time
            continue
        
        # Get next process from queue
        process = ready_queue.popleft()
        
        # Set response time if first execution
        if process.response_time == -1:
            process.response_time = current_time - process.arrival_time
        
        # Execute for time quantum or remaining time (whichever is smaller)
        execution_time = min(time_quantum, process.remaining_time)
        start_time = current_time
        
        process.remaining_time -= execution_time
        current_time += execution_time
        
        # Add to timeline
        create_timeline_entry(timeline, process, start_time, current_time)
        
        # Add newly arrived processes (that arrived during execution)
        while process_idx < len(procs) and procs[process_idx].arrival_time <= current_time:
            ready_queue.append(procs[process_idx])
            process_idx += 1
        
        # Check if process completed
        if process.remaining_time == 0:
            process.completion_time = current_time
            completed.append(process)
        else:
            # Process not complete, add back to queue
            ready_queue.append(process)
    
    return procs, timeline

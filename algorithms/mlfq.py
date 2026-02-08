import copy
from collections import deque
from utils.gantt import create_timeline_entry


def mlfq_schedule(processes, quantums=[2, 4, 8], aging_threshold=10):
    procs = [copy.deepcopy(p) for p in processes]
    timeline = []
    current_time = 0
    completed = []
    
    # Initialize queues (queue 0 has highest priority)
    num_queues = len(quantums)
    queues = [deque() for _ in range(num_queues)]
    
    # Track which queue each process is in and waiting time per queue
    process_queue_level = {p.pid: 0 for p in procs}
    process_wait_time = {p.pid: 0 for p in procs}
    
    # Sort by arrival time
    procs.sort(key=lambda p: p.arrival_time)
    process_idx = 0
    
    while len(completed) < len(procs):
        # Add newly arrived processes to highest priority queue (queue 0)
        while process_idx < len(procs) and procs[process_idx].arrival_time <= current_time:
            queues[0].append(procs[process_idx])
            process_idx += 1
        
        # Find highest priority non-empty queue
        current_queue = -1
        for i in range(num_queues):
            if queues[i]:
                current_queue = i
                break
        
        if current_queue == -1:
            # All queues empty, CPU idle
            if process_idx < len(procs):
                current_time = procs[process_idx].arrival_time
            continue
        
        # Get process from highest priority queue
        process = queues[current_queue].popleft()
        
        # Set response time if first execution
        if process.response_time == -1:
            process.response_time = current_time - process.arrival_time
        
        # Execute for time quantum or remaining time
        quantum = quantums[current_queue]
        execution_time = min(quantum, process.remaining_time)
        start_time = current_time
        
        process.remaining_time -= execution_time
        current_time += execution_time
        
        # Add to timeline
        create_timeline_entry(timeline, process, start_time, current_time)
        
        # Update waiting time for processes in queues
        for q_level in range(num_queues):
            for p in queues[q_level]:
                process_wait_time[p.pid] += execution_time
        
        # Add newly arrived processes during execution
        while process_idx < len(procs) and procs[process_idx].arrival_time <= current_time:
            queues[0].append(procs[process_idx])
            process_idx += 1
        
        # Check aging - promote processes that waited too long
        for q_level in range(1, num_queues):
            promoted = []
            for p in queues[q_level]:
                if process_wait_time[p.pid] >= aging_threshold:
                    promoted.append(p)
                    process_wait_time[p.pid] = 0
                    process_queue_level[p.pid] = max(0, q_level - 1)
            
            for p in promoted:
                queues[q_level].remove(p)
                queues[process_queue_level[p.pid]].append(p)
        
        # Handle completed or continuing process
        if process.remaining_time == 0:
            # Process completed
            process.completion_time = current_time
            completed.append(process)
        else:
            # Process not complete
            # If used full quantum, demote to lower priority queue
            if execution_time == quantum and current_queue < num_queues - 1:
                process_queue_level[process.pid] = current_queue + 1
                queues[current_queue + 1].append(process)
            else:
                # Keep in same queue (didn't use full quantum)
                queues[current_queue].append(process)
            
            process_wait_time[process.pid] = 0
    
    return procs, timeline

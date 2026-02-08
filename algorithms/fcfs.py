import copy
from utils.gantt import create_timeline_entry


def fcfs_schedule(processes):
    # Create a copy to avoid modifying original
    procs = [copy.deepcopy(p) for p in processes]
    
    # Sort by arrival time
    procs.sort(key=lambda p: p.arrival_time)
    
    timeline = []
    current_time = 0
    
    for process in procs:
        # If CPU is idle, jump to next arrival
        if current_time < process.arrival_time:
            current_time = process.arrival_time
        
        # Set response time (first time process gets CPU)
        process.response_time = current_time - process.arrival_time
        
        # Execute process
        start_time = current_time
        current_time += process.burst_time
        process.completion_time = current_time
        
        # Add to timeline
        create_timeline_entry(timeline, process, start_time, current_time)
    
    return procs, timeline

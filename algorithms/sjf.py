import copy
from utils.gantt import create_timeline_entry


def sjf_schedule(processes):
    procs = [copy.deepcopy(p) for p in processes]
    timeline = []
    current_time = 0
    completed = []
    remaining = procs.copy()
    
    while remaining:
        # Get all processes that have arrived
        available = [p for p in remaining if p.arrival_time <= current_time]
        
        if not available:
            # CPU idle - jump to next arrival
            current_time = min(p.arrival_time for p in remaining)
            continue
        
        # Select process with shortest burst time
        process = min(available, key=lambda p: p.burst_time)
        
        # Set response time
        process.response_time = current_time - process.arrival_time
        
        # Execute process to completion
        start_time = current_time
        current_time += process.burst_time
        process.completion_time = current_time
        
        # Add to timeline
        create_timeline_entry(timeline, process, start_time, current_time)
        
        # Mark as completed
        remaining.remove(process)
        completed.append(process)
    
    return completed, timeline

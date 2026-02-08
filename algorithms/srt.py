import copy
from utils.gantt import create_timeline_entry


def srt_schedule(processes):
    procs = [copy.deepcopy(p) for p in processes]
    timeline = []
    current_time = 0
    completed = []
    
    # Get maximum possible time needed
    max_time = sum(p.burst_time for p in procs) + max(p.arrival_time for p in procs) + 10
    
    current_process = None
    execution_start = 0
    
    while len(completed) < len(procs) and current_time < max_time:
        # Get all available processes (arrived and not completed)
        available = [p for p in procs 
                    if p.arrival_time <= current_time and p.remaining_time > 0]
        
        if not available:
            # No process available, CPU idle
            current_time += 1
            current_process = None
            continue
        
        # Select process with shortest remaining time (break ties with arrival time)
        selected = min(available, key=lambda p: (p.remaining_time, p.arrival_time))
        
        # Check if we need to preempt
        if current_process != selected:
            # Save timeline for previous process if it was running
            if current_process is not None:
                create_timeline_entry(timeline, current_process, execution_start, current_time)
            
            # Switch to new process
            current_process = selected
            execution_start = current_time
            
            # Set response time if first execution
            if current_process.response_time == -1:
                current_process.response_time = current_time - current_process.arrival_time
        
        # Execute for 1 time unit
        current_process.remaining_time -= 1
        current_time += 1
        
        # Check if process completed
        if current_process.remaining_time == 0:
            current_process.completion_time = current_time
            # Create timeline entry for the completed process
            create_timeline_entry(timeline, current_process, execution_start, current_time)
            completed.append(current_process)
            current_process = None
    
    # Handle case where algorithm times out (should not happen with correct logic)
    if len(completed) < len(procs):
        print(f"Warning: SRT algorithm timed out. Completed {len(completed)}/{len(procs)} processes")
        # Set completion time for unfinished processes to avoid negative values
        for p in procs:
            if p.completion_time == 0:  # Not completed
                p.completion_time = current_time
    
    return procs, timeline

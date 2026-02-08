"""
Calculate and display scheduling metrics
"""

def calculate_metrics(processes):
    """
    Calculate waiting time, turnaround time, and response time for all processes
    Metrics are already stored in process objects during scheduling
    """
    for process in processes:
        # Turnaround Time = Completion Time - Arrival Time
        process.turnaround_time = process.completion_time - process.arrival_time
        
        # Waiting Time = Turnaround Time - Burst Time
        process.waiting_time = process.turnaround_time - process.burst_time
        
        # Response Time is set during first execution in schedulers


def display_metrics(processes, algorithm_name):
    """Display scheduling metrics in a formatted table"""
    print(f"\n{'='*80}")
    print(f"{'Scheduling Results: ' + algorithm_name:^80}")
    print(f"{'='*80}")
    
    # Table header
    print(f"\n{'PID':<8} {'Arrival':<10} {'Burst':<10} {'Completion':<12} {'Waiting':<10} {'Turnaround':<12} {'Response':<10}")
    print("-" * 80)
    
    # Process data
    total_waiting = 0
    total_turnaround = 0
    total_response = 0
    
    for process in sorted(processes, key=lambda p: p.pid):
        print(f"{process.pid:<8} {process.arrival_time:<10} {process.burst_time:<10} "
              f"{process.completion_time:<12} {process.waiting_time:<10} "
              f"{process.turnaround_time:<12} {process.response_time:<10}")
        
        total_waiting += process.waiting_time
        total_turnaround += process.turnaround_time
        total_response += process.response_time
    
    # Averages
    n = len(processes)
    avg_waiting = total_waiting / n
    avg_turnaround = total_turnaround / n
    avg_response = total_response / n
    
    print("-" * 80)
    print(f"\n{'Average Metrics:':<25}")
    print(f"  Average Waiting Time:     {avg_waiting:.2f}")
    print(f"  Average Turnaround Time:  {avg_turnaround:.2f}")
    print(f"  Average Response Time:    {avg_response:.2f}")
    print(f"{'='*80}\n")
    
    return {
        'avg_waiting': avg_waiting,
        'avg_turnaround': avg_turnaround,
        'avg_response': avg_response
    }

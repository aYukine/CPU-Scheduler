"""
Gantt chart visualization for process scheduling
"""

def display_gantt_chart(timeline):
    """
    Display ASCII Gantt chart
    timeline: list of tuples (process_id, start_time, end_time)
    """
    if not timeline:
        print("No timeline data to display!")
        return
    
    print("\n" + "="*80)
    print("GANTT CHART")
    print("="*80)
    
    # Create the chart
    chart_line = "|"
    time_line = "0"
    
    for pid, start, end in timeline:
        duration = end - start
        # Each unit of time gets 4 characters
        box_width = duration * 4
        
        # Process box
        pid_str = str(pid)
        padding = (box_width - len(pid_str)) // 2
        chart_line += " " * padding + pid_str + " " * (box_width - padding - len(pid_str)) + "|"
        
        # Time markers
        time_str = str(end)
        time_line += " " * (box_width - len(time_str) + 1) + time_str
    
    # Print the chart
    print(chart_line)
    print(time_line)
    print("="*80 + "\n")


def create_timeline_entry(timeline, process, start, end):
    """Helper function to add timeline entry"""
    if start < end:
        timeline.append((process.pid, start, end))

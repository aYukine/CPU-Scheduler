"""
Handle input from console or CSV file
"""
import csv
from process import Process


def read_processes_from_console():
    """Read process information from console input"""
    processes = []
    print("\n=== Enter Process Information ===")
    print("Enter number of processes:")
    try:
        n = int(input())
        
        for i in range(n):
            print(f"\nProcess {i+1}:")
            pid = input("  Process ID (or press Enter for P{}): ".format(i+1)).strip()
            if not pid:
                pid = f"P{i+1}"
            
            arrival = int(input("  Arrival Time: "))
            burst = int(input("  Burst Time: "))
            priority = input("  Priority (optional, press Enter to skip): ").strip()
            priority = int(priority) if priority else 0
            
            processes.append(Process(pid, arrival, burst, priority))
        
        return processes
    except ValueError:
        print("Invalid input! Please enter numeric values.")
        return []


def read_processes_from_file(filename):
    """Read process information from CSV file"""
    processes = []
    try:
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                pid = row['pid']
                arrival = int(row['arrival_time'])
                burst = int(row['burst_time'])
                priority = int(row.get('priority', 0))
                
                processes.append(Process(pid, arrival, burst, priority))
        
        print(f"Successfully loaded {len(processes)} processes from {filename}")
        return processes
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []


def get_time_quantum():
    """Get time quantum for Round Robin"""
    try:
        quantum = int(input("\nEnter time quantum for Round Robin: "))
        return quantum if quantum > 0 else 2
    except ValueError:
        print("Invalid input! Using default quantum = 2")
        return 2

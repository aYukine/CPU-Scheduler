#!/usr/bin/env python3

import sys
from process import Process
from utils.input_handler import read_processes_from_console, read_processes_from_file, get_time_quantum
from utils.metrics import calculate_metrics, display_metrics
from utils.gantt import display_gantt_chart
from algorithms.fcfs import fcfs_schedule
from algorithms.sjf import sjf_schedule
from algorithms.srt import srt_schedule
from algorithms.rr import round_robin_schedule
from algorithms.mlfq import mlfq_schedule


def print_banner():
    """Print welcome banner"""
    print("\n" + "="*80)
    print(" "*20 + "CPU SCHEDULING ALGORITHM SIMULATOR")
    print("="*80 + "\n")


def print_menu():
    """Print main menu"""
    print("\n" + "-"*80)
    print("Select Scheduling Algorithm:")
    print("-"*80)
    print("1. FCFS  - First Come First Serve")
    print("2. SJF   - Shortest Job First (Non-preemptive)")
    print("3. SRT   - Shortest Remaining Time (Preemptive)")
    print("4. RR    - Round Robin")
    print("5. MLFQ  - Multilevel Feedback Queue")
    print("6. Compare All Algorithms")
    print("0. Exit")
    print("-"*80)


def get_input_method():
    """Ask user for input method"""
    print("\nSelect Input Method:")
    print("1. Enter processes manually")
    print("2. Load from CSV file")
    
    choice = input("\nYour choice: ").strip()
    return choice


def run_algorithm(algorithm_choice, processes, time_quantum=2):
    """Run selected scheduling algorithm"""
    
    if algorithm_choice == '1':
        # FCFS
        scheduled_procs, timeline = fcfs_schedule(processes)
        calculate_metrics(scheduled_procs)
        display_gantt_chart(timeline)
        metrics = display_metrics(scheduled_procs, "First Come First Serve (FCFS)")
        return metrics
    
    elif algorithm_choice == '2':
        # SJF
        scheduled_procs, timeline = sjf_schedule(processes)
        calculate_metrics(scheduled_procs)
        display_gantt_chart(timeline)
        metrics = display_metrics(scheduled_procs, "Shortest Job First (SJF)")
        return metrics
    
    elif algorithm_choice == '3':
        # SRT
        scheduled_procs, timeline = srt_schedule(processes)
        calculate_metrics(scheduled_procs)
        display_gantt_chart(timeline)
        metrics = display_metrics(scheduled_procs, "Shortest Remaining Time (SRT)")
        return metrics
    
    elif algorithm_choice == '4':
        # Round Robin
        scheduled_procs, timeline = round_robin_schedule(processes, time_quantum)
        calculate_metrics(scheduled_procs)
        display_gantt_chart(timeline)
        metrics = display_metrics(scheduled_procs, f"Round Robin (RR) - Quantum={time_quantum}")
        return metrics
    
    elif algorithm_choice == '5':
        # MLFQ
        quantums = [2, 4, 8]
        print(f"\nUsing MLFQ with quantums: {quantums}")
        print("Queue 0 (Highest Priority): quantum = 2")
        print("Queue 1: quantum = 4")
        print("Queue 2 (Lowest Priority): quantum = 8")
        
        scheduled_procs, timeline = mlfq_schedule(processes, quantums)
        calculate_metrics(scheduled_procs)
        display_gantt_chart(timeline)
        metrics = display_metrics(scheduled_procs, "Multilevel Feedback Queue (MLFQ)")
        return metrics
    
    else:
        print("Invalid choice!")
        return None


def compare_all_algorithms(processes, time_quantum=2):
    """Run all algorithms and compare results"""
    print("\n" + "="*80)
    print("COMPARING ALL ALGORITHMS")
    print("="*80)
    
    results = {}
    
    # FCFS
    print("\n>>> Running FCFS...")
    scheduled_procs, timeline = fcfs_schedule(processes)
    calculate_metrics(scheduled_procs)
    display_gantt_chart(timeline)
    results['FCFS'] = display_metrics(scheduled_procs, "FCFS")
    
    # SJF
    print("\n>>> Running SJF...")
    scheduled_procs, timeline = sjf_schedule(processes)
    calculate_metrics(scheduled_procs)
    display_gantt_chart(timeline)
    results['SJF'] = display_metrics(scheduled_procs, "SJF")
    
    # SRT
    print("\n>>> Running SRT...")
    scheduled_procs, timeline = srt_schedule(processes)
    calculate_metrics(scheduled_procs)
    display_gantt_chart(timeline)
    results['SRT'] = display_metrics(scheduled_procs, "SRT")
    
    # RR
    print(f"\n>>> Running Round Robin (Quantum={time_quantum})...")
    scheduled_procs, timeline = round_robin_schedule(processes, time_quantum)
    calculate_metrics(scheduled_procs)
    display_gantt_chart(timeline)
    results['RR'] = display_metrics(scheduled_procs, f"RR (Q={time_quantum})")
    
    # MLFQ
    print("\n>>> Running MLFQ...")
    scheduled_procs, timeline = mlfq_schedule(processes, [2, 4, 8])
    calculate_metrics(scheduled_procs)
    display_gantt_chart(timeline)
    results['MLFQ'] = display_metrics(scheduled_procs, "MLFQ")
    
    # Summary comparison
    print("\n" + "="*80)
    print("COMPARISON SUMMARY")
    print("="*80)
    print(f"\n{'Algorithm':<15} {'Avg Waiting':<15} {'Avg Turnaround':<18} {'Avg Response':<15}")
    print("-" * 80)
    
    for algo, metrics in results.items():
        print(f"{algo:<15} {metrics['avg_waiting']:<15.2f} {metrics['avg_turnaround']:<18.2f} {metrics['avg_response']:<15.2f}")
    
    print("="*80 + "\n")


def main():
    print_banner()
    
    input_choice = get_input_method()
    
    processes = []
    time_quantum = 2
    
    if input_choice == '1':
        processes = read_processes_from_console()
    elif input_choice == '2':
        filename = input("Enter CSV filename (e.g., sample_processes.csv): ").strip()
        processes = read_processes_from_file(filename)
    else:
        print("Invalid choice!")
        return
    
    if not processes:
        print("No processes loaded! Exiting...")
        return
    
    print("\nLoaded Processes:")
    print(f"{'PID':<10} {'Arrival':<10} {'Burst':<10} {'Priority':<10}")
    print("-" * 40)
    for p in processes:
        print(f"{p.pid:<10} {p.arrival_time:<10} {p.burst_time:<10} {p.priority:<10}")
    
    while True:
        print_menu()
        choice = input("\nYour choice: ").strip()
        
        if choice == '0':
            print("\nThank you for using CPU Scheduler Simulator!")
            break
        
        elif choice == '6':
            time_quantum = get_time_quantum()
            compare_all_algorithms(processes, time_quantum)
        
        elif choice in ['1', '2', '3', '4', '5']:
            if choice == '4':
                time_quantum = get_time_quantum()
            
            run_algorithm(choice, processes, time_quantum)
        
        else:
            print("Invalid choice! Please try again.")
        
        cont = input("\nPress Enter to continue or 'q' to quit: ").strip().lower()
        if cont == 'q':
            print("\nThank you for using CPU Scheduler Simulator!")
            break


if __name__ == "__main__":
    main()

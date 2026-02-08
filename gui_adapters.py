import copy
from algorithms import fcfs as fcfs_module
from algorithms import sjf as sjf_module
from algorithms import srt as srt_module
from algorithms import rr as rr_module
from algorithms import mlfq as mlfq_module


def convert_timeline_to_gantt(timeline):
    return timeline


def fcfs_schedule(processes):
    procs = [copy.deepcopy(p) for p in processes]
    for p in procs:
        p.reset()
    
    result_procs, timeline = fcfs_module.fcfs_schedule(procs)
    gantt_chart = convert_timeline_to_gantt(timeline)
    for p in result_procs:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
    
    return gantt_chart, result_procs


def sjf_schedule(processes):
    procs = [copy.deepcopy(p) for p in processes]
    for p in procs:
        p.reset()
    
    result_procs, timeline = sjf_module.sjf_schedule(procs)
    gantt_chart = convert_timeline_to_gantt(timeline)
    
    for p in result_procs:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
    
    return gantt_chart, result_procs


def srt_schedule(processes):
    procs = [copy.deepcopy(p) for p in processes]
    for p in procs:
        p.reset()
    
    result_procs, timeline = srt_module.srt_schedule(procs)
    gantt_chart = convert_timeline_to_gantt(timeline)
    
    # Calculate metrics
    for p in result_procs:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
    
    return gantt_chart, result_procs


def rr_schedule(processes, quantum=2):
    procs = [copy.deepcopy(p) for p in processes]
    for p in procs:
        p.reset()
    
    result_procs, timeline = rr_module.round_robin_schedule(procs, quantum)
    gantt_chart = convert_timeline_to_gantt(timeline)
    
    for p in result_procs:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
    
    return gantt_chart, result_procs


def mlfq_schedule(processes, quantums=[2, 4, 8]):
    procs = [copy.deepcopy(p) for p in processes]
    for p in procs:
        p.reset()
    
    result_procs, timeline = mlfq_module.mlfq_schedule(procs, quantums)
    gantt_chart = convert_timeline_to_gantt(timeline)
    
    for p in result_procs:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
    
    return gantt_chart, result_procs

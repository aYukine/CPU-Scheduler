#!/usr/bin/env python3


import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import csv
import copy

from process import Process
from gui_adapters import (
    fcfs_schedule, sjf_schedule, srt_schedule, 
    rr_schedule, mlfq_schedule
)


class SchedulerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduling Algorithm Simulator")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f0f0f0')
        
        self.processes = []
        self.gantt_canvas = None
        self.current_metrics_text = ""
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="CPU Scheduling Algorithm Simulator",
            font=('Arial', 24, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(expand=True)
        
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        left_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 5), expand=False)
        left_panel.configure(width=400)
        
        self.setup_input_panel(left_panel)
        
        right_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.setup_output_panel(right_panel)
    
    def setup_input_panel(self, parent):
        input_title = tk.Label(
            parent,
            text="Process Input",
            font=('Arial', 16, 'bold'),
            bg='white',
            fg='#2c3e50'
        )
        input_title.pack(pady=10)
        
        form_frame = tk.Frame(parent, bg='white')
        form_frame.pack(padx=20, pady=10, fill=tk.X)
        
        tk.Label(form_frame, text="Process ID:", font=('Arial', 10), bg='white').grid(row=0, column=0, sticky='w', pady=5)
        self.pid_entry = tk.Entry(form_frame, width=15)
        self.pid_entry.grid(row=0, column=1, pady=5, padx=5)
        
        tk.Label(form_frame, text="Arrival Time:", font=('Arial', 10), bg='white').grid(row=1, column=0, sticky='w', pady=5)
        self.arrival_entry = tk.Entry(form_frame, width=15)
        self.arrival_entry.grid(row=1, column=1, pady=5, padx=5)
        
        tk.Label(form_frame, text="Burst Time:", font=('Arial', 10), bg='white').grid(row=2, column=0, sticky='w', pady=5)
        self.burst_entry = tk.Entry(form_frame, width=15)
        self.burst_entry.grid(row=2, column=1, pady=5, padx=5)
        
        tk.Label(form_frame, text="Priority (optional):", font=('Arial', 10), bg='white').grid(row=3, column=0, sticky='w', pady=5)
        self.priority_entry = tk.Entry(form_frame, width=15)
        self.priority_entry.grid(row=3, column=1, pady=5, padx=5)
        self.priority_entry.insert(0, "0")
        
        btn_frame = tk.Frame(parent, bg='white')
        btn_frame.pack(pady=10)
        
        tk.Button(
            btn_frame,
            text="Add Process",
            command=self.add_process,
            bg='#27ae60',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=20,
            pady=5,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame,
            text="Clear All",
            command=self.clear_processes,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=20,
            pady=5,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            parent,
            text="Load from CSV",
            command=self.load_from_csv,
            bg='#3498db',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=20,
            pady=5,
            cursor='hand2'
        ).pack(pady=5)
        
        tk.Button(
            parent,
            text="Load Sample Data",
            command=self.load_sample_data,
            bg='#9b59b6',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=20,
            pady=5,
            cursor='hand2'
        ).pack(pady=5)
        
        list_frame = tk.LabelFrame(parent, text="Current Processes", font=('Arial', 12, 'bold'), bg='white')
        list_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        self.process_tree = ttk.Treeview(
            list_frame,
            columns=('PID', 'Arrival', 'Burst', 'Priority'),
            show='headings',
            height=8
        )
        
        self.process_tree.heading('PID', text='PID')
        self.process_tree.heading('Arrival', text='Arrival')
        self.process_tree.heading('Burst', text='Burst')
        self.process_tree.heading('Priority', text='Priority')
        
        self.process_tree.column('PID', width=50)
        self.process_tree.column('Arrival', width=70)
        self.process_tree.column('Burst', width=70)
        self.process_tree.column('Priority', width=70)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.process_tree.yview)
        self.process_tree.configure(yscroll=scrollbar.set)
        
        self.process_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tk.Button(
            parent,
            text="Delete Selected",
            command=self.delete_selected_process,
            bg='#e67e22',
            fg='white',
            font=('Arial', 10),
            padx=15,
            pady=3,
            cursor='hand2'
        ).pack(pady=5)
        
        algo_frame = tk.LabelFrame(parent, text="Select Algorithm", font=('Arial', 12, 'bold'), bg='white')
        algo_frame.pack(padx=20, pady=10, fill=tk.X)
        
        self.algorithm_var = tk.StringVar(value="FCFS")
        
        algorithms = [
            ("FCFS", "FCFS"),
            ("SJF", "SJF"),
            ("SRT", "SRT"),
            ("RR", "RR"),
            ("MLFQ", "MLFQ")
        ]
        
        for text, value in algorithms:
            tk.Radiobutton(
                algo_frame,
                text=text,
                variable=self.algorithm_var,
                value=value,
                bg='white',
                font=('Arial', 10),
                command=self.on_algorithm_change
            ).pack(anchor='w', padx=10, pady=2)
        
        quantum_frame = tk.Frame(parent, bg='white')
        quantum_frame.pack(padx=20, pady=5, fill=tk.X)
        
        tk.Label(quantum_frame, text="Time Quantum:", font=('Arial', 10), bg='white').pack(side=tk.LEFT)
        self.quantum_entry = tk.Entry(quantum_frame, width=10)
        self.quantum_entry.pack(side=tk.LEFT, padx=5)
        self.quantum_entry.insert(0, "2")
        
        run_frame = tk.Frame(parent, bg='white')
        run_frame.pack(pady=15)
        
        tk.Button(
            run_frame,
            text="RUN SIMULATION",
            command=self.run_simulation,
            bg='#16a085',
            fg='white',
            font=('Arial', 14, 'bold'),
            padx=30,
            pady=10,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            run_frame,
            text="SAVE RESULTS",
            command=self.save_results,
            bg='#8e44ad',
            fg='white',
            font=('Arial', 14, 'bold'),
            padx=30,
            pady=10,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
    
    def setup_output_panel(self, parent):
        output_title = tk.Label(
            parent,
            text="Simulation Results",
            font=('Arial', 16, 'bold'),
            bg='white',
            fg='#2c3e50'
        )
        output_title.pack(pady=10)
        
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.gantt_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.gantt_frame, text='Gantt Chart')
        
        self.metrics_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.metrics_frame, text='Metrics')
        
        self.metrics_text = scrolledtext.ScrolledText(
            self.metrics_frame,
            font=('Courier', 10),
            wrap=tk.WORD,
            bg='#f8f9fa'
        )
        self.metrics_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def add_process(self):
        try:
            pid = self.pid_entry.get().strip()
            arrival = int(self.arrival_entry.get().strip())
            burst = int(self.burst_entry.get().strip())
            priority = int(self.priority_entry.get().strip() or "0")
            
            if not pid:
                messagebox.showerror("Error", "Process ID cannot be empty")
                return
            
            if arrival < 0 or burst <= 0:
                messagebox.showerror("Error", "Invalid arrival or burst time")
                return
            
            if any(p.pid == pid for p in self.processes):
                messagebox.showerror("Error", f"Process {pid} already exists")
                return
            
            process = Process(pid, arrival, burst, priority)
            self.processes.append(process)
            
            self.process_tree.insert('', 'end', values=(pid, arrival, burst, priority))
            self.pid_entry.delete(0, tk.END)
            self.arrival_entry.delete(0, tk.END)
            self.burst_entry.delete(0, tk.END)
            self.priority_entry.delete(0, tk.END)
            self.priority_entry.insert(0, "0")
            
            self.pid_entry.focus()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def delete_selected_process(self):
        selected = self.process_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a process to delete")
            return
        
        for item in selected:
            values = self.process_tree.item(item, 'values')
            pid = values[0]
            
            self.processes = [p for p in self.processes if p.pid != pid]
            
            self.process_tree.delete(item)
    
    def clear_processes(self):
        if messagebox.askyesno("Confirm", "Clear all processes?"):
            self.processes.clear()
            for item in self.process_tree.get_children():
                self.process_tree.delete(item)
    
    def load_from_csv(self):
        filename = filedialog.askopenfilename(
            title="Select CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not filename:
            return
        
        try:
            with open(filename, 'r') as f:
                reader = csv.DictReader(f)
                self.clear_processes()
                
                for row in reader:
                    pid = row['pid']
                    arrival = int(row['arrival_time'])
                    burst = int(row['burst_time'])
                    priority = int(row.get('priority', 0))
                    
                    process = Process(pid, arrival, burst, priority)
                    self.processes.append(process)
                    self.process_tree.insert('', 'end', values=(pid, arrival, burst, priority))
            
            messagebox.showinfo("Success", f"Loaded {len(self.processes)} processes")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")
    
    def load_sample_data(self):
        if self.processes and not messagebox.askyesno("Confirm", "Replace current processes with sample data?"):
            return
        
        self.clear_processes()
        
        sample_processes = [
            ("P1", 0, 5, 0),
            ("P2", 1, 3, 0),
            ("P3", 2, 8, 0),
            ("P4", 3, 6, 0),
        ]
        
        for pid, arrival, burst, priority in sample_processes:
            process = Process(pid, arrival, burst, priority)
            self.processes.append(process)
            self.process_tree.insert('', 'end', values=(pid, arrival, burst, priority))
        
        messagebox.showinfo("Success", "Sample data loaded")
    
    def run_simulation(self):
        if not self.processes:
            messagebox.showerror("Error", "Please add at least one process")
            return
        
        algorithm = self.algorithm_var.get()
        
        processes = [copy.deepcopy(p) for p in self.processes]
        
        for p in processes:
            p.reset()
        
        try:
            if algorithm == "FCFS":
                gantt_chart, result_processes = fcfs_schedule(processes)
            elif algorithm == "SJF":
                gantt_chart, result_processes = sjf_schedule(processes)
            elif algorithm == "SRT":
                gantt_chart, result_processes = srt_schedule(processes)
            elif algorithm == "RR":
                quantum = int(self.quantum_entry.get().strip())
                if quantum <= 0:
                    raise ValueError("Quantum must be positive")
                gantt_chart, result_processes = rr_schedule(processes, quantum)
            elif algorithm == "MLFQ":
                quantum = int(self.quantum_entry.get().strip())
                if quantum <= 0:
                    raise ValueError("Quantum must be positive")
                quantums = [quantum, quantum*2, quantum*4]
                gantt_chart, result_processes = mlfq_schedule(processes, quantums)
            else:
                messagebox.showerror("Error", "Invalid algorithm selection")
                return
            
            # Display results
            self.display_gantt_chart(gantt_chart, algorithm)
            self.display_metrics(result_processes, algorithm)
            
            self.notebook.select(0)
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Simulation failed: {str(e)}")
    
    def display_gantt_chart(self, gantt_chart, algorithm):
        for widget in self.gantt_frame.winfo_children():
            widget.destroy()
        
        fig = Figure(figsize=(12, 6), dpi=100)
        ax = fig.add_subplot(111)
        
        merged_gantt = []
        for pid, start, end in gantt_chart:
            if merged_gantt and merged_gantt[-1][0] == pid and merged_gantt[-1][2] == start:
                merged_gantt[-1] = (pid, merged_gantt[-1][1], end)
            else:
                merged_gantt.append((pid, start, end))
        
        unique_pids = list(set(pid for pid, _, _ in merged_gantt))
        colors = plt.cm.Set3(range(len(unique_pids)))
        color_map = {pid: colors[i] for i, pid in enumerate(unique_pids)}
        
        y_pos = 0
        for pid, start, end in merged_gantt:
            duration = end - start
            ax.barh(y_pos, duration, left=start, height=0.8, 
                   color=color_map[pid], edgecolor='black', linewidth=1.5)
            
            mid = start + duration / 2
            ax.text(mid, y_pos, str(pid), ha='center', va='center', 
                   fontweight='bold', fontsize=10)
        
        ax.set_ylim(-0.5, 0.5)
        ax.set_xlabel('Time', fontsize=12, fontweight='bold')
        ax.set_title(f'{algorithm} Scheduling - Gantt Chart', fontsize=14, fontweight='bold')
        ax.set_yticks([])
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        
        max_time = max(end for _, _, end in merged_gantt)
        ax.set_xlim(0, max_time)
        
        if max_time <= 20:
            ax.set_xticks(range(0, max_time + 1))
        elif max_time <= 50:
            ax.set_xticks(range(0, max_time + 1, 2))
        elif max_time <= 100:
            ax.set_xticks(range(0, max_time + 1, 5))
        else:
            step = max(1, max_time // 20)
            ax.set_xticks(range(0, max_time + 1, step))
        
        fig.tight_layout()
    
        canvas = FigureCanvasTkAgg(fig, master=self.gantt_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def display_metrics(self, processes, algorithm):
        self.metrics_text.delete('1.0', tk.END)
        
        output = f"{'='*80}\n"
        output += f"{algorithm} Scheduling Algorithm Results\n"
        output += f"{'='*80}\n\n"
        
        output += f"{'Process':<10} {'Arrival':<10} {'Burst':<10} {'Completion':<12} "
        output += f"{'Turnaround':<12} {'Waiting':<10} {'Response':<10}\n"
        output += f"{'-'*80}\n"
        
        processes.sort(key=lambda p: (p.pid.isdigit() and int(p.pid) or 0, p.pid))
        
        total_tat = 0
        total_wt = 0
        total_rt = 0
        
        for p in processes:
            output += f"{str(p.pid):<10} {p.arrival_time:<10} {p.burst_time:<10} "
            output += f"{p.completion_time:<12} {p.turnaround_time:<12} "
            output += f"{p.waiting_time:<10} {p.response_time:<10}\n"
            
            total_tat += p.turnaround_time
            total_wt += p.waiting_time
            total_rt += p.response_time
        
        n = len(processes)
        avg_tat = total_tat / n
        avg_wt = total_wt / n
        avg_rt = total_rt / n
        
        output += f"\n{'-'*80}\n"
        output += f"{'AVERAGE METRICS':<40}\n"
        output += f"{'-'*80}\n"
        output += f"Average Turnaround Time: {avg_tat:.2f}\n"
        output += f"Average Waiting Time:    {avg_wt:.2f}\n"
        output += f"Average Response Time:   {avg_rt:.2f}\n"
        output += f"{'='*80}\n"
        
        self.metrics_text.insert('1.0', output)
        self.current_metrics_text = output 

    def save_results(self):
        if not self.current_metrics_text:
            messagebox.showwarning("Warning", "No simulation results to save. Please run a simulation first.")
            return
        
        filename = filedialog.asksaveasfilename(
            title="Save Results",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if not filename:
            return
        
        try:
            with open(filename, 'w') as f:
                f.write(self.current_metrics_text)
            messagebox.showinfo("Success", f"Results saved to {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")


def main():
    root = tk.Tk()
    app = SchedulerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

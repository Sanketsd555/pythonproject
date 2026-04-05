import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

class CGPACalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("CGPA Calculator - 4 Years (8 Semesters)")
        self.root.geometry("950x750")
        self.sgpa_entries = []
        self.create_ui()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.root, text="CGPA Calculator Dashboard", 
                        font=("Arial", 18, "bold"), bg="#e8f4f8")
        title.pack(pady=10, fill=tk.X)
        
        # Input frame
        input_frame = tk.LabelFrame(self.root, text="Enter SGPA for Each Semester (4 Years)", 
                                   font=("Arial", 11, "bold"), padx=15, pady=15)
        input_frame.pack(padx=10, pady=10, fill=tk.X)
        
        # Create input sections for 4 years (8 semesters)
        for year in range(1, 5):
            year_frame = tk.Frame(input_frame)
            year_frame.pack(fill=tk.X, pady=8)
            
            year_label = tk.Label(year_frame, text=f"Year {year}:", 
                                 font=("Arial", 10, "bold"), width=10)
            year_label.pack(side=tk.LEFT, padx=5)
            
            for sem in range(1, 3):
                sem_num = (year - 1) * 2 + sem
                sem_label = tk.Label(year_frame, text=f"Sem {sem_num}:", font=("Arial", 9))
                sem_label.pack(side=tk.LEFT, padx=5)
                
                var = tk.DoubleVar(value=0.0)
                entry = tk.Entry(year_frame, textvariable=var, font=("Arial", 10), width=7)
                entry.pack(side=tk.LEFT, padx=2)
                self.sgpa_entries.append(var)
        
        # Button section
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        calc_btn = tk.Button(button_frame, text="Calculate CGPA", 
                            command=self.calculate, font=("Arial", 11, "bold"), 
                            bg="#0066cc", fg="white", padx=15, pady=8)
        calc_btn.pack(side=tk.LEFT, padx=5)
        
        reset_btn = tk.Button(button_frame, text="Reset", 
                             command=self.reset, font=("Arial", 11, "bold"), 
                             bg="#666666", fg="white", padx=15, pady=8)
        reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Results section
        result_frame = tk.LabelFrame(self.root, text="Results", 
                                    font=("Arial", 11, "bold"), padx=15, pady=10)
        result_frame.pack(padx=10, pady=10, fill=tk.X)
        
        self.cgpa_label = tk.Label(result_frame, text="Final CGPA: --", 
                                  font=("Arial", 14, "bold"), fg="#0066cc")
        self.cgpa_label.pack()
        
        self.stats_label = tk.Label(result_frame, 
                                   text="Max: -- | Min: -- | Avg: -- | StdDev: --",
                                   font=("Arial", 10))
        self.stats_label.pack()
        
        # Charts section
        chart_frame = tk.LabelFrame(self.root, text="Visualizations", 
                                   font=("Arial", 11, "bold"), padx=5, pady=5)
        chart_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.chart_frame = chart_frame
    
    def calculate(self):
        """Calculate CGPA from SGPA values"""
        sgpa_list = []
        for var in self.sgpa_entries:
            try:
                val = float(var.get())
                if 0 <= val <= 10:
                    sgpa_list.append(val)
                else:
                    sgpa_list.append(0)
            except:
                sgpa_list.append(0)
        
        if not sgpa_list or all(v == 0 for v in sgpa_list):
            self.cgpa_label.config(text="Final CGPA: Please enter SGPA values", fg="red")
            return
        
        # Calculate metrics
        cgpa = np.mean(sgpa_list)
        max_sgpa = np.max(sgpa_list)
        min_sgpa = np.min(sgpa_list)
        avg_sgpa = np.mean(sgpa_list)
        std_dev = np.std(sgpa_list)
        
        # Update labels
        self.cgpa_label.config(text=f"Final CGPA: {cgpa:.2f}", fg="#0066cc")
        stats_text = f"Max: {max_sgpa:.2f} | Min: {min_sgpa:.2f} | Avg: {avg_sgpa:.2f} | StdDev: {std_dev:.2f}"
        self.stats_label.config(text=stats_text)
        
        # Draw charts
        self.draw_charts(sgpa_list)
    
    def draw_charts(self, sgpa_list):
        """Draw bar chart and trend line"""
        # Clear previous
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        fig = Figure(figsize=(9, 3.2), dpi=100)
        
        # Bar chart
        ax1 = fig.add_subplot(121)
        sems = [f"S{i+1}" for i in range(len(sgpa_list))]
        colors = ['#0066cc' if v >= 8 else '#ff9900' if v >= 6 else '#cc0000' for v in sgpa_list]
        ax1.bar(sems, sgpa_list, color=colors, edgecolor='black')
        ax1.set_ylabel("SGPA")
        ax1.set_title("SGPA by Semester")
        ax1.set_ylim(0, 10)
        ax1.grid(axis='y', alpha=0.3)
        
        # Trend line
        ax2 = fig.add_subplot(122)
        x = np.arange(len(sgpa_list))
        ax2.plot(x, sgpa_list, marker='o', linewidth=2.5, markersize=8, color='#0066cc')
        ax2.axhline(y=np.mean(sgpa_list), color='green', linestyle='--', 
                   linewidth=2, label=f'CGPA: {np.mean(sgpa_list):.2f}')
        ax2.set_ylabel("SGPA")
        ax2.set_xlabel("Semester")
        ax2.set_title("Progress Trend")
        ax2.set_ylim(0, 10)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        ax2.set_xticks(x)
        
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def reset(self):
        """Reset all values"""
        for var in self.sgpa_entries:
            var.set(0.0)
        self.cgpa_label.config(text="Final CGPA: --")
        self.stats_label.config(text="Max: -- | Min: -- | Avg: -- | StdDev: --")
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CGPACalculator(root)
    root.mainloop()

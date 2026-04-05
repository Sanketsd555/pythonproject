import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class CGPACalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CGPA Calculator Dashboard")
        self.root.geometry("1200x850")
        self.root.configure(bg='#f0f0f0')
        
        # SGPA values for 8 semesters
        self.sgpa_values = [tk.DoubleVar(value=7.0) for _ in range(8)]
        self.cgpa_var = tk.StringVar(value="0.00")
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main title
        title_frame = ttk.Frame(self.root)
        title_frame.pack(pady=15, padx=10, fill='x')
        
        title_label = ttk.Label(title_frame, text="📊 CGPA Calculator Dashboard", 
                               font=("Arial", 22, "bold"))
        title_label.pack()
        
        subtitle = ttk.Label(title_frame, text="Enter SGPA for each semester and calculate your Final CGPA",
                            font=("Arial", 10))
        subtitle.pack()
        
        # Input Frame
        input_frame = ttk.LabelFrame(self.root, text="Enter SGPA for Each Semester (4 Years)", padding=15)
        input_frame.pack(pady=10, padx=10, fill='x')
        
        # Create input fields for 8 semesters (2 per year)
        for year in range(1, 5):
            year_frame = ttk.Frame(input_frame)
            year_frame.pack(fill='x', pady=8)
            
            year_label = ttk.Label(year_frame, text=f"Year {year}:", 
                                  font=("Arial", 11, "bold"), width=10)
            year_label.pack(side='left', padx=5)
            
            for sem in range(1, 3):
                sem_num = (year - 1) * 2 + sem
                
                frame = ttk.Frame(year_frame)
                frame.pack(side='left', padx=15)
                
                label = ttk.Label(frame, text=f"Semester {sem_num}:", font=("Arial", 10))
                label.pack(side='left', padx=3)
                
                # Decrease button
                decrease_btn = ttk.Button(frame, text="−", width=2,
                                        command=lambda idx=sem_num-1: self.decrease_value(idx))
                decrease_btn.pack(side='left', padx=2)
                
                spinbox = ttk.Spinbox(frame, from_=0.0, to=10.0, 
                                     textvariable=self.sgpa_values[sem_num-1],
                                     width=6, command=self.calculate_cgpa)
                spinbox.pack(side='left', padx=3)
                
                # Increase button
                increase_btn = ttk.Button(frame, text="+", width=2,
                                        command=lambda idx=sem_num-1: self.increase_value(idx))
                increase_btn.pack(side='left', padx=2)
                
                ttk.Label(frame, text="(0-10)", font=("Arial", 9)).pack(side='left')
        
        # Button Frame
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10, fill='x')
        
        calc_btn = ttk.Button(button_frame, text="📊 Calculate CGPA", command=self.calculate_cgpa)
        calc_btn.pack(side='left', padx=5)
        
        reset_btn = ttk.Button(button_frame, text="🔄 Reset", command=self.reset_values)
        reset_btn.pack(side='left', padx=5)
        
        # Results Frame
        results_frame = ttk.LabelFrame(self.root, text="📈 Results & Statistics", padding=15)
        results_frame.pack(pady=10, padx=10, fill='x')
        
        results_content = ttk.Frame(results_frame)
        results_content.pack(fill='x')
        
        # Display metrics in 4 columns
        self.metric_vars = {}
        metrics = [
            ("Final CGPA", "#667eea"),
            ("Highest SGPA", "#22c55e"),
            ("Lowest SGPA", "#f59e0b"),
            ("Standard Dev", "#ef4444")
        ]
        
        for label, color in metrics:
            col = ttk.Frame(results_content)
            col.pack(side='left', expand=True, padx=10, fill='x')
            
            ttk.Label(col, text=label, font=("Arial", 10, "bold")).pack()
            
            var = tk.StringVar(value="0.00")
            self.metric_vars[label] = var
            
            label_value = ttk.Label(col, textvariable=var, font=("Arial", 18, "bold"))
            label_value.pack()
        
        # Year-wise CGPA Frame
        yearwise_frame = ttk.LabelFrame(self.root, text="📅 Year-wise CGPA Breakdown", padding=15)
        yearwise_frame.pack(pady=10, padx=10, fill='x')
        
        self.yearwise_vars = {}
        for year in range(1, 5):
            col = ttk.Frame(yearwise_frame)
            col.pack(side='left', expand=True, padx=15, fill='x')
            
            ttk.Label(col, text=f"Year {year}", font=("Arial", 11, "bold")).pack()
            
            var = tk.StringVar(value="0.00")
            self.yearwise_vars[f"Year {year}"] = var
            
            label_value = ttk.Label(col, textvariable=var, font=("Arial", 16, "bold"), foreground="#667eea")
            label_value.pack()
            
            ttk.Label(col, text="Semesters:", font=("Arial", 9)).pack()
            sem_label = ttk.Label(col, 
                                 text=f"Sem {(year-1)*2+1} & Sem {(year-1)*2+2}", 
                                 font=("Arial", 9, "italic"))
            sem_label.pack()
        
        # Chart Frame
        self.chart_frame = ttk.LabelFrame(self.root, text="📊 Visual Analysis", padding=10)
        self.chart_frame.pack(pady=10, padx=10, fill='both', expand=True)
        
        self.calculate_cgpa()
    
    def calculate_cgpa(self):
        try:
            values = [v.get() for v in self.sgpa_values]
            
            # Validate values
            for i, val in enumerate(values):
                if not (0 <= val <= 10):
                    messagebox.showerror("Invalid Input", f"Semester {i+1} SGPA must be between 0-10")
                    return
            
            # Calculate CGPA and statistics
            final_cgpa = sum(values) / len(values)
            highest = max(values)
            lowest = min(values)
            mean = final_cgpa
            std_dev = (sum([(x - mean)**2 for x in values]) / len(values)) ** 0.5
            
            # Update main metrics display
            self.metric_vars["Final CGPA"].set(f"{final_cgpa:.2f}")
            self.metric_vars["Highest SGPA"].set(f"{highest:.2f}")
            self.metric_vars["Lowest SGPA"].set(f"{lowest:.2f}")
            self.metric_vars["Standard Dev"].set(f"{std_dev:.2f}")
            
            # Calculate Year-wise CGPA
            year_cgpas = []
            for year in range(1, 5):
                sem1_idx = (year - 1) * 2
                sem2_idx = (year - 1) * 2 + 1
                year_cgpa = (values[sem1_idx] + values[sem2_idx]) / 2
                year_cgpas.append(year_cgpa)
                self.yearwise_vars[f"Year {year}"].set(f"{year_cgpa:.2f}")
            
            # Update charts
            self.plot_charts(values, final_cgpa, year_cgpas)
        
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def plot_charts(self, values, cgpa, year_cgpas):
        # Clear previous charts
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        fig = Figure(figsize=(14, 5), dpi=100)
        fig.patch.set_facecolor('#f0f0f0')
        
        # Bar chart - Semester wise SGPA
        ax1 = fig.add_subplot(131)
        colors = ['#667eea' if v >= cgpa else '#f093fb' for v in values]
        bars = ax1.bar(range(1, 9), values, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
        ax1.axhline(y=cgpa, color='red', linestyle='--', linewidth=2.5, label=f'Final CGPA: {cgpa:.2f}')
        
        # Add value labels on bars
        for i, (bar, val) in enumerate(zip(bars, values)):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
                    f'{val:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        ax1.set_xlabel('Semester', fontsize=11, fontweight='bold')
        ax1.set_ylabel('SGPA', fontsize=11, fontweight='bold')
        ax1.set_title('SGPA by Semester', fontsize=12, fontweight='bold')
        ax1.set_xticks(range(1, 9))
        ax1.set_ylim(0, 10.5)
        ax1.grid(axis='y', alpha=0.3, linestyle='--')
        ax1.legend(loc='upper right', fontsize=9)
        
        # Trend line
        ax2 = fig.add_subplot(132)
        ax2.plot(range(1, 9), values, marker='o', linewidth=2.5, 
                markersize=9, color='#667eea', label='SGPA Trend', zorder=3)
        ax2.axhline(y=cgpa, color='red', linestyle='--', linewidth=2.5, label=f'Final CGPA: {cgpa:.2f}')
        ax2.fill_between(range(1, 9), values, alpha=0.2, color='#667eea')
        
        # Add value labels on points
        for i, val in enumerate(values, 1):
            ax2.text(i, val + 0.25, f'{val:.2f}', ha='center', va='bottom', fontsize=8, fontweight='bold')
        
        ax2.set_xlabel('Semester', fontsize=11, fontweight='bold')
        ax2.set_ylabel('SGPA', fontsize=11, fontweight='bold')
        ax2.set_title('SGPA Trend Over 4 Years', fontsize=12, fontweight='bold')
        ax2.set_xticks(range(1, 9))
        ax2.set_ylim(0, 10.5)
        ax2.grid(alpha=0.3, linestyle='--')
        ax2.legend(loc='upper right', fontsize=9)
        
        # Year-wise CGPA comparison
        ax3 = fig.add_subplot(133)
        colors_year = ['#667eea', '#22c55e', '#f59e0b', '#ef4444']
        bars_year = ax3.bar(range(1, 5), year_cgpas, color=colors_year, edgecolor='black', linewidth=1.5, alpha=0.8)
        ax3.axhline(y=cgpa, color='red', linestyle='--', linewidth=2.5, label=f'Final CGPA: {cgpa:.2f}')
        
        # Add value labels on year bars
        for i, (bar, val) in enumerate(zip(bars_year, year_cgpas)):
            ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
                    f'{val:.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax3.set_xlabel('Year', fontsize=11, fontweight='bold')
        ax3.set_ylabel('CGPA', fontsize=11, fontweight='bold')
        ax3.set_title('Year-wise CGPA', fontsize=12, fontweight='bold')
        ax3.set_xticks(range(1, 5))
        ax3.set_xticklabels([f'Year {i}' for i in range(1, 5)])
        ax3.set_ylim(0, 10.5)
        ax3.grid(axis='y', alpha=0.3, linestyle='--')
        ax3.legend(loc='upper right', fontsize=9)
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def reset_values(self):
        for v in self.sgpa_values:
            v.set(7.0)
        self.calculate_cgpa()
    
    def increase_value(self, index):
        current = self.sgpa_values[index].get()
        if current < 10.0:
            new_value = min(current + 0.1, 10.0)
            self.sgpa_values[index].set(round(new_value, 1))
            self.calculate_cgpa()
    
    def decrease_value(self, index):
        current = self.sgpa_values[index].get()
        if current > 0.0:
            new_value = max(current - 0.1, 0.0)
            self.sgpa_values[index].set(round(new_value, 1))
            self.calculate_cgpa()


if __name__ == "__main__":
    root = tk.Tk()
    app = CGPACalculatorApp(root)
    root.mainloop()

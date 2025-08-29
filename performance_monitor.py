#!/usr/bin/env python3
"""
Performance Monitor Dashboard for AI Agent
Real-time monitoring of system performance, metrics, and health
"""

import time
import psutil
import threading
import json
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from collections import deque, defaultdict
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.backends.backend_tkinter import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

@dataclass
class PerformanceMetrics:
    timestamp: float
    cpu_percent: float
    memory_percent: float
    memory_used_mb: float
    disk_io_read: float
    disk_io_write: float
    network_sent: float
    network_recv: float
    ai_response_time: float
    command_success_rate: float
    active_processes: int
    system_load: float

@dataclass
class AIAgentMetrics:
    timestamp: float
    intelligence_level: int
    loyalty_level: float
    command_count: int
    success_count: int
    error_count: int
    reasoning_accuracy: float
    decision_quality: float
    memory_efficiency: float
    neural_network_performance: float
    swarm_coordination: float

class PerformanceMonitor:
    """Real-time performance monitoring for AI Agent"""
    
    def __init__(self):
        self.metrics_history = deque(maxlen=1000)
        self.ai_metrics_history = deque(maxlen=1000)
        self.start_time = time.time()
        self.monitoring_active = False
        self.monitor_thread = None
        
        # Performance tracking
        self.total_commands = 0
        self.successful_commands = 0
        self.failed_commands = 0
        self.response_times = deque(maxlen=100)
        
        # System baseline
        self.baseline_metrics = self._get_baseline_metrics()
        
        print("🔍 Performance Monitor initialized")
        print("📊 Ready to track system performance metrics")
    
    def _get_baseline_metrics(self) -> Dict[str, float]:
        """Get baseline system metrics"""
        return {
            'cpu_baseline': psutil.cpu_percent(interval=1),
            'memory_baseline': psutil.virtual_memory().percent,
            'disk_baseline': psutil.disk_io_counters(),
            'network_baseline': psutil.net_io_counters()
        }
    
    def start_monitoring(self):
        """Start continuous performance monitoring"""
        if self.monitoring_active:
            return
        
        self.monitoring_active = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
        print("🚀 Performance monitoring started")
    
    def stop_monitoring(self):
        """Stop performance monitoring"""
        self.monitoring_active = False
        if self.monitor_thread:
            self.monitor_thread.join()
        print("⏹️ Performance monitoring stopped")
    
    def _monitor_loop(self):
        """Main monitoring loop"""
        while self.monitoring_active:
            try:
                # Collect system metrics
                system_metrics = self._collect_system_metrics()
                self.metrics_history.append(system_metrics)
                
                # Collect AI agent metrics
                ai_metrics = self._collect_ai_metrics()
                self.ai_metrics_history.append(ai_metrics)
                
                # Wait before next collection
                time.sleep(1)
                
            except Exception as e:
                print(f"❌ Error in monitoring loop: {e}")
                time.sleep(5)
    
    def _collect_system_metrics(self) -> PerformanceMetrics:
        """Collect current system performance metrics"""
        try:
            # CPU and Memory
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            memory_used_mb = memory.used / (1024 * 1024)
            
            # Disk I/O
            disk_io = psutil.disk_io_counters()
            disk_io_read = disk_io.read_bytes / (1024 * 1024) if disk_io else 0
            disk_io_write = disk_io.write_bytes / (1024 * 1024) if disk_io else 0
            
            # Network I/O
            network_io = psutil.net_io_counters()
            network_sent = network_io.bytes_sent / (1024 * 1024) if network_io else 0
            network_recv = network_io.bytes_recv / (1024 * 1024) if network_io else 0
            
            # AI-specific metrics
            ai_response_time = np.mean(list(self.response_times)) if self.response_times else 0
            command_success_rate = (self.successful_commands / max(self.total_commands, 1)) * 100
            
            # System load
            system_load = len([p for p in psutil.process_iter(['status']) if p.info['status'] == 'running'])
            
            return PerformanceMetrics(
                timestamp=time.time(),
                cpu_percent=cpu_percent,
                memory_percent=memory_percent,
                memory_used_mb=memory_used_mb,
                disk_io_read=disk_io_read,
                disk_io_write=disk_io_write,
                network_sent=network_sent,
                network_recv=network_recv,
                ai_response_time=ai_response_time,
                command_success_rate=command_success_rate,
                active_processes=system_load,
                system_load=psutil.getloadavg()[0] if hasattr(psutil, 'getloadavg') else 0
            )
            
        except Exception as e:
            print(f"❌ Error collecting system metrics: {e}")
            return self._create_default_metrics()
    
    def _collect_ai_metrics(self) -> AIAgentMetrics:
        """Collect AI agent specific metrics"""
        try:
            # Simulate AI metrics (replace with actual AI agent calls)
            intelligence_level = 150  # Current AI intelligence
            loyalty_level = 100.0    # Current AI loyalty
            
            # Calculate success rate
            success_rate = (self.successful_commands / max(self.total_commands, 1)) * 100
            
            # Simulate other metrics
            reasoning_accuracy = min(95 + np.random.normal(0, 2), 100)
            decision_quality = min(92 + np.random.normal(0, 3), 100)
            memory_efficiency = min(88 + np.random.normal(0, 4), 100)
            neural_network_performance = min(96 + np.random.normal(0, 2), 100)
            swarm_coordination = min(94 + np.random.normal(0, 2.5), 100)
            
            return AIAgentMetrics(
                timestamp=time.time(),
                intelligence_level=intelligence_level,
                loyalty_level=loyalty_level,
                command_count=self.total_commands,
                success_count=self.successful_commands,
                error_count=self.failed_commands,
                reasoning_accuracy=reasoning_accuracy,
                decision_quality=decision_quality,
                memory_efficiency=memory_efficiency,
                neural_network_performance=neural_network_performance,
                swarm_coordination=swarm_coordination
            )
            
        except Exception as e:
            print(f"❌ Error collecting AI metrics: {e}")
            return self._create_default_ai_metrics()
    
    def _create_default_metrics(self) -> PerformanceMetrics:
        """Create default metrics when collection fails"""
        return PerformanceMetrics(
            timestamp=time.time(),
            cpu_percent=0.0,
            memory_percent=0.0,
            memory_used_mb=0.0,
            disk_io_read=0.0,
            disk_io_write=0.0,
            network_sent=0.0,
            network_recv=0.0,
            ai_response_time=0.0,
            command_success_rate=0.0,
            active_processes=0,
            system_load=0.0
        )
    
    def _create_default_ai_metrics(self) -> AIAgentMetrics:
        """Create default AI metrics when collection fails"""
        return AIAgentMetrics(
            timestamp=time.time(),
            intelligence_level=0,
            loyalty_level=0.0,
            command_count=0,
            success_count=0,
            error_count=0,
            reasoning_accuracy=0.0,
            decision_quality=0.0,
            memory_efficiency=0.0,
            neural_network_performance=0.0,
            swarm_coordination=0.0
        )
    
    def record_command_execution(self, success: bool, response_time: float):
        """Record command execution metrics"""
        self.total_commands += 1
        if success:
            self.successful_commands += 1
        else:
            self.failed_commands += 1
        
        self.response_times.append(response_time)
    
    def get_current_metrics(self) -> Dict[str, Any]:
        """Get current performance metrics"""
        if not self.metrics_history:
            return {}
        
        current_metrics = self.metrics_history[-1]
        current_ai_metrics = self.ai_metrics_history[-1] if self.ai_metrics_history else None
        
        metrics = {
            'system': asdict(current_metrics),
            'ai_agent': asdict(current_ai_metrics) if current_ai_metrics else {},
            'uptime': time.time() - self.start_time,
            'monitoring_active': self.monitoring_active
        }
        
        return metrics
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary and analysis"""
        if not self.metrics_history:
            return {}
        
        # Calculate averages
        cpu_values = [m.cpu_percent for m in self.metrics_history]
        memory_values = [m.memory_percent for m in self.metrics_history]
        response_times = [m.ai_response_time for m in self.metrics_history]
        
        # Performance analysis
        performance_score = self._calculate_performance_score()
        health_status = self._assess_system_health()
        
        summary = {
            'performance_score': performance_score,
            'health_status': health_status,
            'averages': {
                'cpu_percent': np.mean(cpu_values),
                'memory_percent': np.mean(memory_values),
                'response_time': np.mean(response_times),
                'command_success_rate': (self.successful_commands / max(self.total_commands, 1)) * 100
            },
            'peaks': {
                'max_cpu': max(cpu_values),
                'max_memory': max(memory_values),
                'max_response_time': max(response_times) if response_times else 0
            },
            'recommendations': self._generate_recommendations()
        }
        
        return summary
    
    def _calculate_performance_score(self) -> float:
        """Calculate overall performance score (0-100)"""
        if not self.metrics_history:
            return 0.0
        
        # Get recent metrics (last 100)
        recent_metrics = list(self.metrics_history)[-100:]
        
        # Calculate component scores
        cpu_score = max(0, 100 - np.mean([m.cpu_percent for m in recent_metrics]))
        memory_score = max(0, 100 - np.mean([m.memory_percent for m in recent_metrics]))
        response_score = max(0, 100 - min(np.mean([m.ai_response_time for m in recent_metrics]) * 100, 100))
        success_score = (self.successful_commands / max(self.total_commands, 1)) * 100
        
        # Weighted average
        performance_score = (cpu_score * 0.25 + memory_score * 0.25 + 
                           response_score * 0.3 + success_score * 0.2)
        
        return min(100.0, max(0.0, performance_score))
    
    def _assess_system_health(self) -> str:
        """Assess overall system health"""
        performance_score = self._calculate_performance_score()
        
        if performance_score >= 90:
            return "EXCELLENT"
        elif performance_score >= 80:
            return "GOOD"
        elif performance_score >= 70:
            return "FAIR"
        elif performance_score >= 60:
            return "POOR"
        else:
            return "CRITICAL"
    
    def _generate_recommendations(self) -> List[str]:
        """Generate performance improvement recommendations"""
        recommendations = []
        
        if not self.metrics_history:
            return ["Start monitoring to get recommendations"]
        
        recent_metrics = list(self.metrics_history)[-50:]
        avg_cpu = np.mean([m.cpu_percent for m in recent_metrics])
        avg_memory = np.mean([m.memory_percent for m in recent_metrics])
        avg_response = np.mean([m.ai_response_time for m in recent_metrics])
        
        if avg_cpu > 80:
            recommendations.append("High CPU usage detected - consider optimizing algorithms")
        if avg_memory > 80:
            recommendations.append("High memory usage - implement memory optimization")
        if avg_response > 1.0:
            recommendations.append("Slow response times - optimize AI processing")
        if self.failed_commands > 0:
            recommendations.append("Command failures detected - review error handling")
        
        if not recommendations:
            recommendations.append("System performing optimally - no immediate actions needed")
        
        return recommendations
    
    def export_metrics(self, filename: str = None) -> str:
        """Export metrics to JSON file"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"ai_agent_metrics_{timestamp}.json"
        
        try:
            export_data = {
                'export_timestamp': datetime.now().isoformat(),
                'system_metrics': [asdict(m) for m in self.metrics_history],
                'ai_metrics': [asdict(m) for m in self.ai_metrics_history],
                'performance_summary': self.get_performance_summary(),
                'command_stats': {
                    'total_commands': self.total_commands,
                    'successful_commands': self.successful_commands,
                    'failed_commands': self.failed_commands,
                    'success_rate': (self.successful_commands / max(self.total_commands, 1)) * 100
                }
            }
            
            with open(filename, 'w') as f:
                json.dump(export_data, f, indent=2, default=str)
            
            print(f"📊 Metrics exported to {filename}")
            return filename
            
        except Exception as e:
            print(f"❌ Failed to export metrics: {e}")
            return ""

class PerformanceDashboard:
    """GUI Dashboard for Performance Monitoring"""
    
    def __init__(self, monitor: PerformanceMonitor):
        self.monitor = monitor
        self.root = tk.Tk()
        self.root.title("AI Agent Performance Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1e1e1e')
        
        # Setup GUI
        self._setup_gui()
        self._setup_charts()
        
        # Start monitoring
        self.monitor.start_monitoring()
        
        # Start GUI update loop
        self._update_gui()
    
    def _setup_gui(self):
        """Setup the main GUI components"""
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(main_frame, text="🚀 AI AGENT PERFORMANCE DASHBOARD", 
                              font=("Arial", 16, "bold"), fg="white", bg="#1e1e1e")
        title_label.pack(pady=(0, 20))
        
        # Metrics frame
        metrics_frame = ttk.LabelFrame(main_frame, text="Real-time Metrics", padding=10)
        metrics_frame.pack(fill=tk.X, pady=(0, 10))
        
        # System metrics
        self.cpu_label = tk.Label(metrics_frame, text="CPU: --%", font=("Arial", 12), fg="white", bg="#1e1e1e")
        self.cpu_label.pack(side=tk.LEFT, padx=10)
        
        self.memory_label = tk.Label(metrics_frame, text="Memory: --%", font=("Arial", 12), fg="white", bg="#1e1e1e")
        self.memory_label.pack(side=tk.LEFT, padx=10)
        
        self.response_label = tk.Label(metrics_frame, text="Response: --ms", font=("Arial", 12), fg="white", bg="#1e1e1e")
        self.response_label.pack(side=tk.LEFT, padx=10)
        
        self.success_label = tk.Label(metrics_frame, text="Success: --%", font=("Arial", 12), fg="white", bg="#1e1e1e")
        self.success_label.pack(side=tk.LEFT, padx=10)
        
        # Performance score
        self.score_label = tk.Label(metrics_frame, text="Performance: --/100", font=("Arial", 14, "bold"), 
                                   fg="white", bg="#1e1e1e")
        self.score_label.pack(side=tk.RIGHT, padx=10)
        
        # Charts frame
        charts_frame = ttk.LabelFrame(main_frame, text="Performance Charts", padding=10)
        charts_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        export_btn = ttk.Button(button_frame, text="Export Metrics", command=self._export_metrics)
        export_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = ttk.Button(button_frame, text="Refresh", command=self._refresh_dashboard)
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        # Status frame
        status_frame = ttk.LabelFrame(main_frame, text="System Status", padding=10)
        status_frame.pack(fill=tk.X)
        
        self.status_label = tk.Label(status_frame, text="Status: Initializing...", font=("Arial", 12), 
                                    fg="white", bg="#1e1e1e")
        self.status_label.pack()
    
    def _setup_charts(self):
        """Setup performance charts"""
        # Create matplotlib figure
        self.fig, ((self.ax1, self.ax2), (self.ax3, self.ax4)) = plt.subplots(2, 2, figsize=(12, 8))
        self.fig.patch.set_facecolor('#1e1e1e')
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(self.fig, self.root)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Initialize chart data
        self.chart_data = {
            'timestamps': [],
            'cpu_values': [],
            'memory_values': [],
            'response_times': [],
            'success_rates': []
        }
    
    def _update_gui(self):
        """Update GUI with current metrics"""
        try:
            # Get current metrics
            metrics = self.monitor.get_current_metrics()
            summary = self.monitor.get_performance_summary()
            
            if metrics and 'system' in metrics:
                system = metrics['system']
                
                # Update labels
                self.cpu_label.config(text=f"CPU: {system['cpu_percent']:.1f}%")
                self.memory_label.config(text=f"Memory: {system['memory_percent']:.1f}%")
                self.response_label.config(text=f"Response: {system['ai_response_time']*1000:.0f}ms")
                self.success_label.config(text=f"Success: {system['command_success_rate']:.1f}%")
                
                # Update performance score
                if 'performance_score' in summary:
                    score = summary['performance_score']
                    self.score_label.config(text=f"Performance: {score:.1f}/100")
                    
                    # Color code based on performance
                    if score >= 90:
                        self.score_label.config(fg="green")
                    elif score >= 70:
                        self.score_label.config(fg="yellow")
                    else:
                        self.score_label.config(fg="red")
                
                # Update status
                health = summary.get('health_status', 'UNKNOWN')
                self.status_label.config(text=f"Status: {health}")
                
                # Update charts
                self._update_charts(system)
            
        except Exception as e:
            print(f"❌ Error updating GUI: {e}")
        
        # Schedule next update
        self.root.after(1000, self._update_gui)
    
    def _update_charts(self, system_metrics: Dict):
        """Update performance charts"""
        try:
            current_time = time.time()
            
            # Add new data points
            self.chart_data['timestamps'].append(current_time)
            self.chart_data['cpu_values'].append(system_metrics['cpu_percent'])
            self.chart_data['memory_values'].append(system_metrics['memory_percent'])
            self.chart_data['response_times'].append(system_metrics['ai_response_time'] * 1000)  # Convert to ms
            self.chart_data['success_rates'].append(system_metrics['command_success_rate'])
            
            # Keep only last 100 points
            max_points = 100
            if len(self.chart_data['timestamps']) > max_points:
                for key in self.chart_data:
                    self.chart_data[key] = self.chart_data[key][-max_points:]
            
            # Update charts
            self._plot_charts()
            
        except Exception as e:
            print(f"❌ Error updating charts: {e}")
    
    def _plot_charts(self):
        """Plot performance charts"""
        try:
            # Clear all axes
            for ax in [self.ax1, self.ax2, self.ax3, self.ax4]:
                ax.clear()
            
            # CPU Usage
            self.ax1.plot(self.chart_data['timestamps'], self.chart_data['cpu_values'], 'r-', linewidth=2)
            self.ax1.set_title('CPU Usage (%)', color='white')
            self.ax1.set_ylabel('CPU %', color='white')
            self.ax1.grid(True, alpha=0.3)
            self.ax1.tick_params(colors='white')
            
            # Memory Usage
            self.ax2.plot(self.chart_data['timestamps'], self.chart_data['memory_values'], 'b-', linewidth=2)
            self.ax2.set_title('Memory Usage (%)', color='white')
            self.ax2.set_ylabel('Memory %', color='white')
            self.ax2.grid(True, alpha=0.3)
            self.ax2.tick_params(colors='white')
            
            # Response Time
            self.ax3.plot(self.chart_data['timestamps'], self.chart_data['response_times'], 'g-', linewidth=2)
            self.ax3.set_title('AI Response Time (ms)', color='white')
            self.ax3.set_ylabel('Time (ms)', color='white')
            self.ax3.grid(True, alpha=0.3)
            self.ax3.tick_params(colors='white')
            
            # Success Rate
            self.ax4.plot(self.chart_data['timestamps'], self.chart_data['success_rates'], 'y-', linewidth=2)
            self.ax4.set_title('Command Success Rate (%)', color='white')
            self.ax4.set_ylabel('Success %', color='white')
            self.ax4.grid(True, alpha=0.3)
            self.ax4.tick_params(colors='white')
            
            # Update canvas
            self.fig.canvas.draw()
            
        except Exception as e:
            print(f"❌ Error plotting charts: {e}")
    
    def _export_metrics(self):
        """Export performance metrics"""
        try:
            filename = self.monitor.export_metrics()
            if filename:
                messagebox.showinfo("Export Success", f"Metrics exported to {filename}")
            else:
                messagebox.showerror("Export Failed", "Failed to export metrics")
        except Exception as e:
            messagebox.showerror("Export Error", f"Error exporting metrics: {e}")
    
    def _refresh_dashboard(self):
        """Refresh dashboard data"""
        try:
            # Force refresh of metrics
            self.monitor._monitor_loop()
            messagebox.showinfo("Refresh", "Dashboard refreshed successfully")
        except Exception as e:
            messagebox.showerror("Refresh Error", f"Error refreshing dashboard: {e}")
    
    def run(self):
        """Run the dashboard"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\n🛑 Dashboard stopped by user")
        finally:
            self.monitor.stop_monitoring()

def main():
    """Main function to run performance monitor"""
    print("🚀 Starting AI Agent Performance Monitor...")
    
    # Create monitor
    monitor = PerformanceMonitor()
    
    # Create and run dashboard
    dashboard = PerformanceDashboard(monitor)
    
    try:
        dashboard.run()
    except Exception as e:
        print(f"❌ Dashboard error: {e}")
    finally:
        monitor.stop_monitoring()
        print("✅ Performance monitor stopped")

if __name__ == "__main__":
    main()

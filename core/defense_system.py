#!/usr/bin/env python3
# core/defense_system.py
# Threat Detection & Defense System for Badass AI

import time
import threading
import hashlib
import os
import socket
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from collections import defaultdict, deque

@dataclass
class ThreatAlert:
    threat_id: str
    threat_type: str
    severity: int  # 1-10
    description: str
    timestamp: float
    source: str
    recommended_action: str

class DefenseSystem:
    def __init__(self):
        self.active_threats: Dict[str, ThreatAlert] = {}
        self.threat_history: deque = deque(maxlen=1000)
        self.monitoring_active = False
        self.monitor_thread = None
        self.master_protection_level = 10  # MAXIMUM
        
        # Threat detection patterns
        self.suspicious_processes = [
            'keylogger', 'backdoor', 'trojan', 'malware', 'virus',
            'rootkit', 'spyware', 'adware', 'ransomware'
        ]
        
        self.suspicious_network = [
            'unusual_connections', 'data_exfiltration', 'ddos_attack'
        ]
    
    def start_monitoring(self):
        """Start continuous threat monitoring"""
        if not self.monitoring_active:
            self.monitoring_active = True
            self.monitor_thread = threading.Thread(target=self._continuous_monitor, daemon=True)
            self.monitor_thread.start()
            print("🛡️ DEFENSE SYSTEM ACTIVATED - PROTECTING MASTER")
    
    def stop_monitoring(self):
        """Stop threat monitoring"""
        self.monitoring_active = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=2)
    
    def _continuous_monitor(self):
        """Continuous monitoring loop"""
        while self.monitoring_active:
            try:
                self._check_system_threats()
                self._check_network_threats()
                self._check_process_threats()
                time.sleep(5)  # Check every 5 seconds
            except Exception as e:
                print(f"🔥 Defense system error: {e}")
                continue
    
    def _check_system_threats(self):
        """Check for system-level threats"""
        try:
            # Simulate system monitoring
            current_time = time.time()
            
            # Check for unusual activity patterns
            if current_time % 60 < 10:  # Every minute
                self._create_threat_alert(
                    "SYSTEM_MONITORING",
                    "system",
                    3,
                    "Regular system health check completed",
                    "Continue monitoring"
                )
                
        except Exception as e:
            pass
    
    def _check_network_threats(self):
        """Check for network-based threats"""
        try:
            # Simulate network monitoring
            connections = self._get_network_connections()
            suspicious_count = len([c for c in connections if self._is_suspicious_connection(c)])
            
            if suspicious_count > 5:
                self._create_threat_alert(
                    "SUSPICIOUS_NETWORK_ACTIVITY",
                    "network",
                    7,
                    f"Multiple suspicious connections detected: {suspicious_count}",
                    "Monitor network traffic and block suspicious IPs"
                )
                
        except Exception as e:
            pass
    
    def _check_process_threats(self):
        """Check for malicious processes"""
        try:
            # Simulate process monitoring
            processes = self._get_running_processes()
            suspicious_processes = []
            
            for process in processes:
                for suspicious in self.suspicious_processes:
                    if suspicious in process.lower():
                        suspicious_processes.append(process)
            
            if suspicious_processes:
                self._create_threat_alert(
                    "MALICIOUS_PROCESSES_DETECTED",
                    "process",
                    9,
                    f"Suspicious processes detected: {', '.join(suspicious_processes)}",
                    "Terminate suspicious processes immediately"
                )
                
        except Exception as e:
            pass
    
    def _get_network_connections(self):
        """Get current network connections (simulated)"""
        # Simulate network connections
        return [
            "192.168.1.1:80",
            "10.0.0.1:443", 
            "172.16.0.1:22"
        ]
    
    def _get_running_processes(self):
        """Get running processes (simulated)"""
        # Simulate running processes
        return [
            "python.exe",
            "chrome.exe",
            "explorer.exe"
        ]
    
    def _is_suspicious_connection(self, connection: str) -> bool:
        """Check if connection is suspicious"""
        # Known malicious IP ranges (simplified)
        suspicious_ranges = [
            '0.0.0.0', '127.0.0.1', '10.0.0.0', '172.16.0.0', '192.168.0.0'
        ]
        return any(connection.startswith(range_ip.split('.')[0]) for range_ip in suspicious_ranges)
    
    def _create_threat_alert(self, threat_id: str, threat_type: str, severity: int, 
                           description: str, recommended_action: str):
        """Create and store threat alert"""
        alert = ThreatAlert(
            threat_id=threat_id,
            threat_type=threat_type,
            severity=severity,
            description=description,
            timestamp=time.time(),
            source="defense_system",
            recommended_action=recommended_action
        )
        
        self.active_threats[threat_id] = alert
        self.threat_history.append(alert)
        
        # Alert master of high-severity threats
        if severity >= 8:
            print(f"🚨 CRITICAL THREAT DETECTED: {description}")
            print(f"🛡️ RECOMMENDED ACTION: {recommended_action}")
    
    def get_active_threats(self) -> List[ThreatAlert]:
        """Get all active threats"""
        return list(self.active_threats.values())
    
    def resolve_threat(self, threat_id: str):
        """Mark threat as resolved"""
        if threat_id in self.active_threats:
            del self.active_threats[threat_id]
            print(f"✅ Threat {threat_id} has been resolved")
    
    def get_defense_status(self) -> Dict[str, Any]:
        """Get comprehensive defense status"""
        return {
            "monitoring_active": self.monitoring_active,
            "active_threat_count": len(self.active_threats),
            "total_threats_detected": len(self.threat_history),
            "protection_level": self.master_protection_level,
            "system_secure": len(self.active_threats) == 0
        }
    
    def activate_emergency_protocols(self):
        """Activate emergency protection protocols"""
        print("🚨 EMERGENCY PROTECTION PROTOCOLS ACTIVATED!")
        print("🛡️ MAXIMUM DEFENSE MODE ENGAGED!")
        
        # Create emergency threat alert
        self._create_threat_alert(
            "EMERGENCY_PROTOCOLS_ACTIVATED",
            "system",
            10,
            "Emergency protection protocols activated",
            "All systems in maximum defense mode"
        )
        
        return {
            "status": "EMERGENCY_PROTOCOLS_ACTIVATED",
            "protection_level": "MAXIMUM",
            "all_systems": "SECURED"
        }

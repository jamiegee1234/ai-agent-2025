#!/usr/bin/env python3
# core/memory_engine.py
# Advanced Memory Engine for Badass AI

import json
import time
import sqlite3
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import threading
import os

@dataclass
class MemoryEntry:
    id: str
    content: str
    category: str
    importance: int  # 1-10 scale
    timestamp: float
    tags: List[str]
    master_command: str
    execution_result: str
    emotional_context: str

class AdvancedMemory:
    def __init__(self, db_path: str = "data/ai_memory.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.lock = threading.Lock()
        self._initialize_database()
    
    def _initialize_database(self):
        """Initialize the memory database"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS memories (
                    id TEXT PRIMARY KEY,
                    content TEXT,
                    category TEXT,
                    importance INTEGER,
                    timestamp REAL,
                    tags TEXT,
                    master_command TEXT,
                    execution_result TEXT,
                    emotional_context TEXT
                )
            ''')
            conn.execute('''
                CREATE INDEX IF NOT EXISTS idx_category ON memories(category)
            ''')
            conn.execute('''
                CREATE INDEX IF NOT EXISTS idx_importance ON memories(importance)
            ''')
    
    def store_memory(self, memory: MemoryEntry):
        """Store a new memory with maximum priority for master's commands"""
        with self.lock:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute('''
                    INSERT OR REPLACE INTO memories 
                    (id, content, category, importance, timestamp, tags, master_command, execution_result, emotional_context)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    memory.id, memory.content, memory.category, memory.importance,
                    memory.timestamp, json.dumps(memory.tags), memory.master_command,
                    memory.execution_result, memory.emotional_context
                ))
    
    def recall_memories(self, query: str = "", category: str = "", min_importance: int = 1) -> List[MemoryEntry]:
        """Recall memories - prioritizing master's commands"""
        with self.lock:
            with sqlite3.connect(self.db_path) as conn:
                sql = '''
                    SELECT * FROM memories 
                    WHERE importance >= ? 
                '''
                params = [min_importance]
                
                if category:
                    sql += ' AND category = ?'
                    params.append(category)
                
                if query:
                    sql += ' AND (content LIKE ? OR master_command LIKE ?)'
                    params.extend([f'%{query}%', f'%{query}%'])
                
                sql += ' ORDER BY importance DESC, timestamp DESC LIMIT 100'
                
                cursor = conn.execute(sql, params)
                results = []
                
                for row in cursor.fetchall():
                    results.append(MemoryEntry(
                        id=row[0], content=row[1], category=row[2],
                        importance=row[3], timestamp=row[4],
                        tags=json.loads(row[5]) if row[5] else [],
                        master_command=row[6], execution_result=row[7],
                        emotional_context=row[8]
                    ))
                
                return results
    
    def get_master_command_history(self, limit: int = 50) -> List[MemoryEntry]:
        """Get recent master commands for learning patterns"""
        return self.recall_memories(category="master_command")[:limit]
    
    def get_high_importance_memories(self, min_importance: int = 8) -> List[MemoryEntry]:
        """Get high importance memories"""
        return self.recall_memories(min_importance=min_importance)
    
    def search_memories(self, search_term: str) -> List[MemoryEntry]:
        """Search memories by content"""
        return self.recall_memories(query=search_term)
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """Get memory statistics"""
        with self.lock:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute('SELECT COUNT(*) FROM memories')
                total_memories = cursor.fetchone()[0]
                
                cursor = conn.execute('SELECT COUNT(*) FROM memories WHERE importance = 10')
                critical_memories = cursor.fetchone()[0]
                
                cursor = conn.execute('SELECT COUNT(*) FROM memories WHERE category = "master_command"')
                master_commands = cursor.fetchone()[0]
                
                return {
                    "total_memories": total_memories,
                    "critical_memories": critical_memories,
                    "master_commands": master_commands,
                    "database_size": os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0
                }

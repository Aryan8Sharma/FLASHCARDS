import json
import os
from datetime import datetime
from typing import Dict, List

class AnalyticsService:
    def __init__(self, storage_file: str = "analytics_data.json"):
        self.storage_file = storage_file
        self.data = self._load_data()
    
    def _load_data(self) -> Dict:
        """Load analytics data from JSON file"""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    return json.load(f)
            except Exception:
                pass
        
        # Initialize with default structure
        return {
            "uploads": [],
            "flashcards": [],
            "summaries": [],
            "questions": [],
            "totals": {
                "uploads": 0,
                "flashcards": 0,
                "summaries": 0,
                "questions": 0
            }
        }
    
    def _save_data(self):
        """Save analytics data to JSON file"""
        try:
            with open(self.storage_file, 'w') as f:
                json.dump(self.data, f, indent=2)
        except Exception as e:
            print(f"Error saving analytics: {e}")
    
    def track_upload(self, filename: str):
        """Track a document upload"""
        self.data["uploads"].append({
            "filename": filename,
            "timestamp": datetime.now().isoformat()
        })
        self.data["totals"]["uploads"] += 1
        self._save_data()
    
    def track_flashcards(self, count: int):
        """Track flashcard generation"""
        self.data["flashcards"].append({
            "count": count,
            "timestamp": datetime.now().isoformat()
        })
        self.data["totals"]["flashcards"] += count
        self._save_data()
    
    def track_summary(self):
        """Track summary generation"""
        self.data["summaries"].append({
            "timestamp": datetime.now().isoformat()
        })
        self.data["totals"]["summaries"] += 1
        self._save_data()
    
    def track_question(self, question: str):
        """Track a chat question"""
        self.data["questions"].append({
            "question": question,
            "timestamp": datetime.now().isoformat()
        })
        self.data["totals"]["questions"] += 1
        self._save_data()
    
    def get_analytics(self) -> Dict:
        """Get analytics summary"""
        # Calculate study time based on activity (rough estimate)
        total_activities = (
            self.data["totals"]["uploads"] +
            self.data["totals"]["flashcards"] +
            self.data["totals"]["summaries"] +
            self.data["totals"]["questions"]
        )
        
        # Estimate 15 minutes per activity
        study_time_hours = round((total_activities * 15) / 60, 1)
        
        # Get activity by day for the last 7 days
        activity_by_day = self._get_activity_by_day()
        
        return {
            "totals": {
                "uploads": self.data["totals"]["uploads"],
                "flashcards": self.data["totals"]["flashcards"],
                "summaries": self.data["totals"]["summaries"],
                "questions": self.data["totals"]["questions"],
                "study_time": study_time_hours
            },
            "activity_by_day": activity_by_day
        }
    
    def _get_activity_by_day(self) -> List[Dict]:
        """Get activity grouped by day for the last 7 days"""
        from collections import defaultdict
        from datetime import datetime, timedelta
        
        # Initialize last 7 days
        today = datetime.now().date()
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        activity_map = defaultdict(int)
        
        # Count activities per day
        all_activities = (
            self.data["uploads"] +
            self.data["flashcards"] +
            self.data["summaries"] +
            self.data["questions"]
        )
        
        for activity in all_activities:
            try:
                timestamp = datetime.fromisoformat(activity["timestamp"])
                day_name = timestamp.strftime("%a")
                # Estimate 15 minutes per activity
                activity_map[day_name] += 0.25
            except Exception:
                continue
        
        # Build result for last 7 days
        result = []
        for i in range(7):
            day_date = today - timedelta(days=6-i)
            day_name = day_date.strftime("%a")
            result.append({
                "day": day_name,
                "hours": round(activity_map.get(day_name, 0), 1)
            })
        
        return result

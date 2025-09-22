"""
Data models for the Be Healthy WhatsApp Assistant
"""
from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
import json
import os


class MacroTargets(BaseModel):
    """Daily macro targets"""
    calories: int = 2000
    protein: float = 80.0
    carbs: float = 250.0
    fat: float = 55.0


class FoodEntry(BaseModel):
    """Individual food entry"""
    id: str
    timestamp: str
    food: str
    calories: float
    protein: float
    carbs: float
    fat: float


class ActivityData(BaseModel):
    """Daily activity data"""
    steps: int = 0
    calories_burned: float = 0.0


class DailyData(BaseModel):
    """Complete daily data structure"""
    date: str
    targets: MacroTargets
    entries: List[FoodEntry] = []
    activity: ActivityData = ActivityData()


class DataManager:
    """Manages JSON data storage and retrieval"""
    
    def __init__(self, data_file: str = "health_data.json"):
        self.data_file = data_file
        self.data: Dict[str, DailyData] = {}
        self.load_data()
    
    def load_data(self):
        """Load data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    raw_data = json.load(f)
                    for date, daily_data in raw_data.items():
                        self.data[date] = DailyData(**daily_data)
            except Exception as e:
                print(f"Error loading data: {e}")
                self.data = {}
        else:
            self.data = {}
    
    def save_data(self):
        """Save data to JSON file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(
                    {date: daily_data.model_dump() for date, daily_data in self.data.items()},
                    f,
                    indent=2
                )
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def get_daily_data(self, date: str) -> DailyData:
        """Get daily data for a specific date"""
        if date not in self.data:
            self.data[date] = DailyData(
                date=date,
                targets=MacroTargets()
            )
        return self.data[date]
    
    def add_food_entry(self, date: str, entry: FoodEntry):
        """Add a food entry for a specific date"""
        daily_data = self.get_daily_data(date)
        daily_data.entries.append(entry)
        self.save_data()
    
    def update_food_entry(self, date: str, entry_id: str, updated_entry: FoodEntry):
        """Update a food entry"""
        daily_data = self.get_daily_data(date)
        for i, entry in enumerate(daily_data.entries):
            if entry.id == entry_id:
                daily_data.entries[i] = updated_entry
                break
        self.save_data()
    
    def delete_food_entry(self, date: str, entry_id: str):
        """Delete a food entry"""
        daily_data = self.get_daily_data(date)
        daily_data.entries = [entry for entry in daily_data.entries if entry.id != entry_id]
        self.save_data()
    
    def update_activity(self, date: str, activity: ActivityData):
        """Update activity data for a specific date"""
        daily_data = self.get_daily_data(date)
        daily_data.activity = activity
        self.save_data()
    
    def get_weekly_summary(self, start_date: str) -> Dict[str, Any]:
        """Get weekly summary data"""
        from datetime import datetime, timedelta
        
        start = datetime.strptime(start_date, "%Y-%m-%d")
        weekly_data = {}
        
        for i in range(7):
            current_date = (start + timedelta(days=i)).strftime("%Y-%m-%d")
            if current_date in self.data:
                daily_data = self.data[current_date]
                weekly_data[current_date] = {
                    "total_calories": sum(entry.calories for entry in daily_data.entries),
                    "total_protein": sum(entry.protein for entry in daily_data.entries),
                    "total_carbs": sum(entry.carbs for entry in daily_data.entries),
                    "total_fat": sum(entry.fat for entry in daily_data.entries),
                    "steps": daily_data.activity.steps,
                    "calories_burned": daily_data.activity.calories_burned
                }
        
        return weekly_data

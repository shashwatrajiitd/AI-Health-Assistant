#!/usr/bin/env python3
"""
Fix existing data with new fallback nutrition system
"""
import os
from dotenv import load_dotenv
from data_models import DataManager, FoodEntry
from gemini_integration import GeminiHealthAssistant
from datetime import datetime

def fix_existing_entries():
    """Fix existing entries with 0 nutrition values"""
    print("🔧 Fixing existing data with new nutrition estimates...")
    
    # Load environment
    load_dotenv()
    
    # Initialize components
    data_manager = DataManager()
    gemini_assistant = GeminiHealthAssistant(os.getenv("GEMINI_API_KEY", "demo_key"))
    
    fixed_count = 0
    
    for date, daily_data in data_manager.data.items():
        for entry in daily_data.entries:
            # Check if entry has 0 nutrition values
            if (entry.calories == 0 and entry.protein == 0 and 
                entry.carbs == 0 and entry.fat == 0):
                
                print(f"  Fixing: {entry.food}")
                
                # Get new nutrition estimate
                new_nutrition = gemini_assistant.parse_food_entry(entry.food)
                
                # Update the entry
                entry.calories = new_nutrition['calories']
                entry.protein = new_nutrition['protein']
                entry.carbs = new_nutrition['carbs']
                entry.fat = new_nutrition['fat']
                
                print(f"    → {entry.calories:.0f} cal, {entry.protein:.1f}g protein, {entry.carbs:.1f}g carbs, {entry.fat:.1f}g fat")
                fixed_count += 1
    
    # Save the updated data
    data_manager.save_data()
    
    print(f"\n✅ Fixed {fixed_count} entries!")
    return fixed_count

def show_current_summary():
    """Show current data summary"""
    data_manager = DataManager()
    today = datetime.now().strftime("%Y-%m-%d")
    
    if today in data_manager.data:
        daily_data = data_manager.data[today]
        total_calories = sum(entry.calories for entry in daily_data.entries)
        total_protein = sum(entry.protein for entry in daily_data.entries)
        total_carbs = sum(entry.carbs for entry in daily_data.entries)
        total_fat = sum(entry.fat for entry in daily_data.entries)
        
        print(f"\n📊 Current summary for {today}:")
        print(f"  Entries: {len(daily_data.entries)}")
        print(f"  Total calories: {total_calories:.0f}")
        print(f"  Total protein: {total_protein:.1f}g")
        print(f"  Total carbs: {total_carbs:.1f}g")
        print(f"  Total fat: {total_fat:.1f}g")
        
        print(f"\n  Recent entries:")
        for entry in daily_data.entries:
            print(f"    - {entry.food}: {entry.calories:.0f} cal, {entry.protein:.1f}g protein")

def main():
    """Main function"""
    print("🏥 Fixing Existing Health Data")
    print("=" * 40)
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        return
    
    try:
        # Show current data
        show_current_summary()
        
        # Fix existing entries
        fixed_count = fix_existing_entries()
        
        if fixed_count > 0:
            print("\n📊 Updated summary:")
            show_current_summary()
        
        print("\n✅ Data fixing completed!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Personal Data Setup Script for Be Healthy WhatsApp Assistant
"""
import json
from datetime import datetime
from data_models import DataManager, MacroTargets

def setup_personal_targets():
    """Set up your personal nutrition targets"""
    print("🎯 Setting up your personal nutrition targets...")
    print()
    
    # Get user input for targets
    print("Enter your daily nutrition targets:")
    calories = int(input("Daily calories (default 2000): ") or "2000")
    protein = float(input("Daily protein in grams (default 80): ") or "80")
    carbs = float(input("Daily carbs in grams (default 250): ") or "250")
    fat = float(input("Daily fat in grams (default 55): ") or "55")
    
    # Create targets object
    targets = MacroTargets(
        calories=calories,
        protein=protein,
        carbs=carbs,
        fat=fat
    )
    
    print(f"\n✅ Your targets have been set:")
    print(f"   Calories: {targets.calories}")
    print(f"   Protein: {targets.protein}g")
    print(f"   Carbs: {targets.carbs}g")
    print(f"   Fat: {targets.fat}g")
    
    return targets

def setup_today_data():
    """Set up today's data with personal targets"""
    data_manager = DataManager()
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Get personal targets
    targets = setup_personal_targets()
    
    # Create today's data
    daily_data = data_manager.get_daily_data(today)
    daily_data.targets = targets
    data_manager.save_data()
    
    print(f"\n📅 Today's data ({today}) has been initialized with your targets!")
    return daily_data

def show_current_data():
    """Show current data summary"""
    data_manager = DataManager()
    today = datetime.now().strftime("%Y-%m-%d")
    
    if today in data_manager.data:
        daily_data = data_manager.data[today]
        print(f"\n📊 Current data for {today}:")
        print(f"   Entries: {len(daily_data.entries)}")
        print(f"   Steps: {daily_data.activity.steps}")
        print(f"   Calories burned: {daily_data.activity.calories_burned}")
        
        if daily_data.entries:
            total_calories = sum(entry.calories for entry in daily_data.entries)
            total_protein = sum(entry.protein for entry in daily_data.entries)
            print(f"   Total calories consumed: {total_calories:.0f}")
            print(f"   Total protein consumed: {total_protein:.1f}g")
    else:
        print(f"\n📅 No data found for {today}")

def clear_all_data():
    """Clear all data (with confirmation)"""
    print("⚠️  WARNING: This will delete ALL your health data!")
    confirm = input("Are you sure? Type 'yes' to confirm: ")
    
    if confirm.lower() == 'yes':
        data_manager = DataManager()
        data_manager.data = {}
        data_manager.save_data()
        print("🗑️  All data has been cleared!")
    else:
        print("❌ Data clearing cancelled.")

def main():
    """Main setup menu"""
    print("🏥 Be Healthy WhatsApp Assistant - Personal Setup")
    print("=" * 50)
    
    while True:
        print("\nChoose an option:")
        print("1. Set up personal nutrition targets")
        print("2. Initialize today's data")
        print("3. Show current data")
        print("4. Clear all data")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            setup_personal_targets()
        elif choice == '2':
            setup_today_data()
        elif choice == '3':
            show_current_data()
        elif choice == '4':
            clear_all_data()
        elif choice == '5':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

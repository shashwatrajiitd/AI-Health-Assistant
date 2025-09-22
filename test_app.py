"""
Test script for Be Healthy WhatsApp Assistant
"""
import requests
import json
from datetime import datetime, timedelta
import time


class BeHealthyTester:
    """Test class for the Be Healthy Assistant API"""
    
    def __init__(self, base_url="http://localhost:5001"):
        self.base_url = base_url
        self.test_date = datetime.now().strftime("%Y-%m-%d")
    
    def test_health_check(self):
        """Test health check endpoint"""
        print("Testing health check...")
        try:
            response = requests.get(f"{self.base_url}/health")
            if response.status_code == 200:
                print("✅ Health check passed")
                print(f"   Data entries: {response.json().get('data_entries', 0)}")
            else:
                print(f"❌ Health check failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Health check error: {e}")
    
    def test_add_food(self, food_items):
        """Test adding food entries"""
        print(f"\nTesting food logging with {len(food_items)} items...")
        
        for food in food_items:
            try:
                payload = {
                    "food": food,
                    "date": self.test_date
                }
                response = requests.post(
                    f"{self.base_url}/add-food",
                    json=payload,
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"✅ Added: {data['message']}")
                else:
                    print(f"❌ Failed to add {food}: {response.status_code}")
            except Exception as e:
                print(f"❌ Error adding {food}: {e}")
    
    def test_daily_summary(self):
        """Test daily summary generation"""
        print(f"\nTesting daily summary for {self.test_date}...")
        try:
            response = requests.get(f"{self.base_url}/daily-summary/{self.test_date}")
            if response.status_code == 200:
                data = response.json()
                print("✅ Daily summary generated")
                print(f"   Summary preview: {data['summary'][:100]}...")
            else:
                print(f"❌ Daily summary failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Daily summary error: {e}")
    
    def test_meal_suggestion(self, meal_type="dinner"):
        """Test meal suggestion"""
        print(f"\nTesting {meal_type} suggestion...")
        try:
            payload = {
                "meal_type": meal_type,
                "date": self.test_date
            }
            response = requests.post(
                f"{self.base_url}/suggest-meal",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                data = response.json()
                print("✅ Meal suggestion generated")
                print(f"   Suggestion preview: {data['suggestion'][:100]}...")
            else:
                print(f"❌ Meal suggestion failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Meal suggestion error: {e}")
    
    def test_activity_sync(self):
        """Test activity data sync"""
        print(f"\nTesting activity sync for {self.test_date}...")
        try:
            response = requests.post(f"{self.base_url}/sync-activity/{self.test_date}")
            if response.status_code == 200:
                data = response.json()
                print("✅ Activity synced")
                print(f"   Steps: {data['activity']['steps']}")
                print(f"   Calories burned: {data['activity']['calories_burned']}")
            else:
                print(f"❌ Activity sync failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Activity sync error: {e}")
    
    def test_weekly_summary(self):
        """Test weekly summary"""
        start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        print(f"\nTesting weekly summary from {start_date}...")
        try:
            response = requests.get(f"{self.base_url}/weekly-summary/{start_date}")
            if response.status_code == 200:
                data = response.json()
                print("✅ Weekly summary generated")
                print(f"   Nutrition data entries: {len(data['nutrition_data'])}")
                print(f"   Activity data available: {'activity_data' in data}")
            else:
                print(f"❌ Weekly summary failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Weekly summary error: {e}")
    
    def test_data_retrieval(self):
        """Test raw data retrieval"""
        print(f"\nTesting data retrieval for {self.test_date}...")
        try:
            response = requests.get(f"{self.base_url}/data/{self.test_date}")
            if response.status_code == 200:
                data = response.json()
                print("✅ Data retrieved")
                print(f"   Entries: {len(data['entries'])}")
                print(f"   Target calories: {data['targets']['calories']}")
            else:
                print(f"❌ Data retrieval failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Data retrieval error: {e}")
    
    def run_all_tests(self):
        """Run all tests"""
        print("🚀 Starting Be Healthy Assistant Tests")
        print("=" * 50)
        
        # Test basic functionality
        self.test_health_check()
        
        # Test food logging
        test_foods = [
            "1 apple",
            "2 eggs with toast",
            "Chicken salad with olive oil",
            "1 cup rice with dal"
        ]
        self.test_add_food(test_foods)
        
        # Test activity sync
        self.test_activity_sync()
        
        # Test data retrieval
        self.test_data_retrieval()
        
        # Test AI features
        self.test_daily_summary()
        self.test_meal_suggestion("breakfast")
        self.test_meal_suggestion("lunch")
        self.test_meal_suggestion("dinner")
        
        # Test weekly summary
        self.test_weekly_summary()
        
        print("\n" + "=" * 50)
        print("✅ All tests completed!")
        print("\nTo test WhatsApp integration:")
        print("1. Set up your WhatsApp webhook")
        print("2. Send messages to your WhatsApp number")
        print("3. Check the webhook endpoint logs")


def main():
    """Main test function"""
    tester = BeHealthyTester()
    
    # Check if server is running
    try:
        response = requests.get(f"{tester.base_url}/")
        if response.status_code != 200:
            print("❌ Server is not running. Please start the app first:")
            print("   python app.py")
            return
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        print("Please start the app first: python app.py")
        return
    
    # Run tests
    tester.run_all_tests()


if __name__ == "__main__":
    main()

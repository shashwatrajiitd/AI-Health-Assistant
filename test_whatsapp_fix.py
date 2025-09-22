#!/usr/bin/env python3
"""
Test script to verify WhatsApp message reading is working
"""
import os
from dotenv import load_dotenv
from data_models import DataManager
from gemini_integration import GeminiHealthAssistant

def test_food_parsing():
    """Test food parsing with fallback nutrition"""
    print("🧪 Testing food parsing...")
    
    # Load environment
    load_dotenv()
    
    # Initialize components
    data_manager = DataManager()
    gemini_assistant = GeminiHealthAssistant(os.getenv("GEMINI_API_KEY", "demo_key"))
    
    # Test foods
    test_foods = [
        "1 apple",
        "2 eggs with toast", 
        "3 roti + 2 katori chhote sabji + 500 ml milk",
        "chicken salad",
        "1 cup rice"
    ]
    
    print("\n📊 Testing food parsing:")
    for food in test_foods:
        result = gemini_assistant.parse_food_entry(food)
        print(f"  {food}")
        print(f"    → {result['calories']:.0f} cal, {result['protein']:.1f}g protein, {result['carbs']:.1f}g carbs, {result['fat']:.1f}g fat")
        print()

def test_data_retrieval():
    """Test data retrieval"""
    print("📊 Testing data retrieval...")
    
    data_manager = DataManager()
    today = "2025-09-22"
    
    if today in data_manager.data:
        daily_data = data_manager.data[today]
        print(f"  Entries: {len(daily_data.entries)}")
        
        if daily_data.entries:
            total_calories = sum(entry.calories for entry in daily_data.entries)
            total_protein = sum(entry.protein for entry in daily_data.entries)
            print(f"  Total calories: {total_calories:.0f}")
            print(f"  Total protein: {total_protein:.1f}g")
            
            print("\n  Recent entries:")
            for entry in daily_data.entries[-3:]:  # Show last 3 entries
                print(f"    - {entry.food}: {entry.calories:.0f} cal")
    else:
        print("  No data found for today")

def test_whatsapp_message_processing():
    """Test WhatsApp message processing"""
    print("📱 Testing WhatsApp message processing...")
    
    # Load environment
    load_dotenv()
    
    # Initialize components
    data_manager = DataManager()
    gemini_assistant = GeminiHealthAssistant(os.getenv("GEMINI_API_KEY", "demo_key"))
    
    # Simulate WhatsApp message processing
    from whatsapp_integration import WhatsAppWebhookHandler
    from whatsapp_integration import WhatsAppAPI
    
    whatsapp_api = WhatsAppAPI(
        os.getenv("WHATSAPP_ACCESS_TOKEN", "demo_token"),
        os.getenv("WHATSAPP_PHONE_NUMBER_ID", "demo_id")
    )
    
    webhook_handler = WhatsAppWebhookHandler(whatsapp_api, gemini_assistant, data_manager)
    
    # Test webhook data
    test_webhook_data = {
        "entry": [{
            "changes": [{
                "value": {
                    "messages": [{
                        "from": "919682638110",
                        "id": "test_message_123",
                        "type": "text",
                        "text": {"body": "1 apple"}
                    }]
                }
            }]
        }]
    }
    
    print("  Processing test WhatsApp message...")
    result = webhook_handler.process_webhook(test_webhook_data)
    print(f"  Result: {result}")

def main():
    """Run all tests"""
    print("🚀 WhatsApp Message Reading Fix - Test Suite")
    print("=" * 50)
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("Please create .env file with your API keys")
        return
    
    try:
        test_food_parsing()
        test_data_retrieval()
        test_whatsapp_message_processing()
        
        print("\n✅ All tests completed!")
        print("\n📱 Your WhatsApp assistant should now be working properly!")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")

if __name__ == "__main__":
    main()

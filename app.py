"""
Main Flask application for Be Healthy WhatsApp Assistant
"""
from flask import Flask, request, jsonify
import os
from dotenv import load_dotenv
from datetime import datetime
import json

from data_models import DataManager
from gemini_integration import GeminiHealthAssistant
from whatsapp_integration import WhatsAppAPI, WhatsAppWebhookHandler
from healthkit_integration import HealthKitIntegration, MockHealthKitIntegration

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Initialize components
data_manager = DataManager()
gemini_assistant = GeminiHealthAssistant(os.getenv("GEMINI_API_KEY", "demo_key"))
whatsapp_api = WhatsAppAPI(
    os.getenv("WHATSAPP_ACCESS_TOKEN", "demo_token"),
    os.getenv("WHATSAPP_PHONE_NUMBER_ID", "demo_id")
)

# Use mock HealthKit integration for demo purposes
# In production, use: HealthKitIntegration(os.getenv("HEALTHKIT_APP_ID"), os.getenv("HEALTHKIT_APP_SECRET"))
healthkit = MockHealthKitIntegration()

webhook_handler = WhatsAppWebhookHandler(whatsapp_api, gemini_assistant, data_manager)


@app.route("/", methods=["GET"])
def home():
    """Home endpoint"""
    return jsonify({
        "message": "Be Healthy WhatsApp Assistant",
        "status": "running",
        "version": "1.0.0"
    })


@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    """WhatsApp webhook endpoint"""
    if request.method == "GET":
        # Webhook verification
        verify_token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")
        
        if verify_token and challenge:
            expected_token = os.getenv("WHATSAPP_VERIFY_TOKEN")
            if verify_token == expected_token:
                return challenge
            else:
                return "Verification failed", 403
        else:
            return "Missing verification parameters", 400
    
    elif request.method == "POST":
        # Process incoming messages
        try:
            webhook_data = request.get_json()
            result = webhook_handler.process_webhook(webhook_data)
            return jsonify(result)
        except Exception as e:
            print(f"Error processing webhook: {e}")
            return jsonify({"status": "error", "error": str(e)}), 500


@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "data_entries": len(data_manager.data)
    })


@app.route("/daily-summary/<date>", methods=["GET"])
def get_daily_summary(date):
    """Get daily summary for a specific date"""
    try:
        daily_data = data_manager.get_daily_data(date)
        summary = gemini_assistant.generate_daily_summary(daily_data)
        
        # Sync activity data
        activity_data = healthkit.sync_daily_activity(date)
        from data_models import ActivityData
        activity_obj = ActivityData(**activity_data)
        data_manager.update_activity(date, activity_obj)
        
        return jsonify({
            "date": date,
            "summary": summary,
            "data": daily_data.model_dump()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/weekly-summary/<start_date>", methods=["GET"])
def get_weekly_summary(start_date):
    """Get weekly summary starting from a specific date"""
    try:
        weekly_data = data_manager.get_weekly_summary(start_date)
        activity_summary = healthkit.get_weekly_activity_summary(start_date)
        
        return jsonify({
            "start_date": start_date,
            "nutrition_data": weekly_data,
            "activity_data": activity_summary
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/add-food", methods=["POST"])
def add_food_entry():
    """Add a food entry via API"""
    try:
        data = request.get_json()
        date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
        food_text = data.get("food", "")
        
        if not food_text:
            return jsonify({"error": "Food description required"}), 400
        
        # Parse food with Gemini
        parsed_food = gemini_assistant.parse_food_entry(food_text)
        
        # Create food entry
        from data_models import FoodEntry
        entry = FoodEntry(
            id=f"api_{datetime.now().timestamp()}",
            timestamp=datetime.now().isoformat(),
            food=parsed_food["food"],
            calories=parsed_food["calories"],
            protein=parsed_food["protein"],
            carbs=parsed_food["carbs"],
            fat=parsed_food["fat"]
        )
        
        data_manager.add_food_entry(date, entry)
        
        return jsonify({
            "status": "success",
            "entry": entry.model_dump(),
            "message": f"Added {parsed_food['food']} to {date}"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/suggest-meal", methods=["POST"])
def suggest_meal():
    """Get meal suggestion via API"""
    try:
        data = request.get_json()
        date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
        meal_type = data.get("meal_type", "dinner")
        
        daily_data = data_manager.get_daily_data(date)
        suggestion = gemini_assistant.suggest_meal(daily_data, meal_type)
        
        return jsonify({
            "date": date,
            "meal_type": meal_type,
            "suggestion": suggestion
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/sync-activity/<date>", methods=["POST"])
def sync_activity(date):
    """Sync activity data for a specific date"""
    try:
        activity_data = healthkit.sync_daily_activity(date)
        from data_models import ActivityData
        activity_obj = ActivityData(**activity_data)
        data_manager.update_activity(date, activity_obj)
        
        return jsonify({
            "date": date,
            "activity": activity_data,
            "status": "synced"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/data/<date>", methods=["GET"])
def get_daily_data(date):
    """Get raw daily data for a specific date"""
    try:
        daily_data = data_manager.get_daily_data(date)
        return jsonify(daily_data.model_dump())
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/data/<date>", methods=["DELETE"])
def clear_daily_data(date):
    """Clear all data for a specific date"""
    try:
        if date in data_manager.data:
            del data_manager.data[date]
            data_manager.save_data()
            return jsonify({"status": "cleared", "date": date})
        else:
            return jsonify({"error": "Date not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_ENV") == "development"
    
    print(f"Starting Be Healthy WhatsApp Assistant on port {port}")
    print(f"Debug mode: {debug}")
    
    app.run(host="0.0.0.0", port=port, debug=debug)

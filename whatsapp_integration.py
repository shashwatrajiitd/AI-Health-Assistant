"""
WhatsApp Cloud API integration
"""
import requests  # pyright: ignore[reportMissingModuleSource]
import json
from typing import Dict, Any, Optional
import os


class WhatsAppAPI:
    """Handles WhatsApp Cloud API interactions"""
    
    def __init__(self, access_token: str, phone_number_id: str):
        self.access_token = access_token
        self.phone_number_id = phone_number_id
        self.base_url = f"https://graph.facebook.com/v18.0/{phone_number_id}/messages"
        self.headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
    
    def send_message(self, to: str, message: str) -> Dict[str, Any]:
        """Send a text message to a WhatsApp number"""
        # Ensure phone number is in correct format (remove + if present)
        phone_number = to.replace("+", "") if to.startswith("+") else to
        
        payload = {
            "messaging_product": "whatsapp",
            "to": phone_number,
            "type": "text",
            "text": {
                "body": message
            }
        }
        
        try:
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload
            )
            print(f"Response status: {response.status_code}")
            print(f"Response content: {response.text}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error sending WhatsApp message: {e}")
            print(f"Request payload: {payload}")
            return {"error": str(e)}
    
    def send_template_message(self, to: str, template_name: str, language_code: str = "en") -> Dict[str, Any]:
        """Send a template message"""
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "template",
            "template": {
                "name": template_name,
                "language": {
                    "code": language_code
                }
            }
        }
        
        try:
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error sending template message: {e}")
            return {"error": str(e)}
    
    def mark_as_read(self, message_id: str) -> Dict[str, Any]:
        """Mark a message as read"""
        # WhatsApp doesn't have a direct "mark as read" API
        # We'll just return success for now
        print(f"Message {message_id} would be marked as read")
        return {"status": "success"}
    
    def get_media_url(self, media_id: str) -> Optional[str]:
        """Get media URL from media ID"""
        url = f"https://graph.facebook.com/v18.0/{media_id}"
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            return response.json().get("url")
        except requests.exceptions.RequestException as e:
            print(f"Error getting media URL: {e}")
            return None
    
    def download_media(self, media_url: str) -> Optional[bytes]:
        """Download media content"""
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            response = requests.get(media_url, headers=headers)
            response.raise_for_status()
            return response.content
        except requests.exceptions.RequestException as e:
            print(f"Error downloading media: {e}")
            return None


class WhatsAppWebhookHandler:
    """Handles incoming WhatsApp webhook messages"""
    
    def __init__(self, whatsapp_api, gemini_assistant, data_manager):
        self.whatsapp_api = whatsapp_api
        self.gemini_assistant = gemini_assistant
        self.data_manager = data_manager
    
    def process_webhook(self, webhook_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process incoming webhook data"""
        try:
            # Extract message data
            entry = webhook_data.get("entry", [])
            if not entry:
                return {"status": "no_entry"}
            
            changes = entry[0].get("changes", [])
            if not changes:
                return {"status": "no_changes"}
            
            value = changes[0].get("value", {})
            messages = value.get("messages", [])
            
            if not messages:
                return {"status": "no_messages"}
            
            message = messages[0]
            from_number = message.get("from")
            message_id = message.get("id")
            message_type = message.get("type")
            
            # Mark message as read
            self.whatsapp_api.mark_as_read(message_id)
            
            # Process different message types
            if message_type == "text":
                return self._process_text_message(from_number, message)
            elif message_type == "image":
                return self._process_image_message(from_number, message)
            else:
                return {"status": "unsupported_message_type"}
                
        except Exception as e:
            print(f"Error processing webhook: {e}")
            return {"status": "error", "error": str(e)}
    
    def _process_text_message(self, from_number: str, message: Dict[str, Any]) -> Dict[str, Any]:
        """Process text messages"""
        text_content = message.get("text", {}).get("body", "")
        
        # Get current date
        from datetime import datetime
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        # Get daily data
        daily_data = self.data_manager.get_daily_data(current_date)
        
        # Process with Gemini
        gemini_response = self.gemini_assistant.process_user_message(text_content, daily_data)
        
        # Handle different response types
        if gemini_response["type"] == "food_entry":
            # Add food entry to data
            food_data = gemini_response["data"]
            entry = {
                "id": message.get("id"),
                "timestamp": datetime.now().isoformat(),
                "food": food_data["food"],
                "calories": food_data["calories"],
                "protein": food_data["protein"],
                "carbs": food_data["carbs"],
                "fat": food_data["fat"]
            }
            
            from data_models import FoodEntry
            food_entry = FoodEntry(**entry)
            self.data_manager.add_food_entry(current_date, food_entry)
        
        # Send response back to user
        response_text = gemini_response["response"]
        print(f"Sending message to: {from_number}")
        print(f"Message content: {response_text}")
        
        # Send message back to the original sender (your personal number)
        try:
            result = self.whatsapp_api.send_message(from_number, response_text)
            if "error" in result:
                print(f"Could not send WhatsApp message: {result['error']}")
            else:
                print("✅ WhatsApp message sent successfully!")
        except Exception as e:
            print(f"Error sending WhatsApp message: {e}")
        
        return {
            "status": "processed",
            "message_type": gemini_response["type"],
            "response_sent": True
        }
    
    def _process_image_message(self, from_number: str, message: Dict[str, Any]) -> Dict[str, Any]:
        """Process image messages (for food photos)"""
        # For now, just acknowledge the image
        response_text = "I received your food photo! I'm still learning to analyze images, but you can describe what you ate in text and I'll help track it."
        self.whatsapp_api.send_message(from_number, response_text)
        
        return {
            "status": "processed",
            "message_type": "image",
            "response_sent": True
        }
    
    def verify_webhook(self, verify_token: str, challenge: str) -> Optional[str]:
        """Verify webhook during setup"""
        expected_token = os.getenv("WHATSAPP_VERIFY_TOKEN")
        if verify_token == expected_token:
            return challenge
        return None

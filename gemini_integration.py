"""
Gemini AI integration for food parsing and recommendations
"""
import google.generativeai as genai
from typing import Dict, Any, List
import json
import os
from datetime import datetime
from data_models import DailyData, FoodEntry, MacroTargets


class GeminiHealthAssistant:
    """Handles all Gemini AI interactions for health assistance"""
    
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        self.setup_system_prompt()
    
    def setup_system_prompt(self):
        """Set up the system prompt for the health assistant"""
        self.system_prompt = """
        You are a personal health and nutrition assistant integrated with WhatsApp. 
        Your role is to help users track their food intake, provide nutritional analysis, 
        and offer personalized meal recommendations.
        
        Key capabilities:
        1. Parse food entries and extract nutritional information (calories, protein, carbs, fat)
        2. Provide daily nutritional summaries
        3. Suggest meals based on remaining daily targets
        4. Offer recipe guidance and cooking instructions
        5. Answer health and nutrition questions
        
        Always respond in a friendly, helpful tone. When parsing food entries, 
        provide accurate nutritional estimates. When suggesting meals, consider 
        the user's remaining daily targets and preferences.
        
        Format responses for WhatsApp messaging - keep them concise but informative.
        """
    
    def parse_food_entry(self, food_text: str) -> Dict[str, Any]:
        """Parse a food entry and extract nutritional information"""
        prompt = f"""
        Parse this food entry and extract nutritional information: "{food_text}"
        
        Return a JSON object with the following structure:
        {{
            "food": "cleaned food description",
            "calories": estimated_calories,
            "protein": estimated_protein_grams,
            "carbs": estimated_carbs_grams,
            "fat": estimated_fat_grams,
            "confidence": "high/medium/low"
        }}
        
        Use your knowledge of nutrition to provide accurate estimates. 
        If the food description is unclear, make reasonable assumptions and set confidence to "low".
        """
        
        try:
            response = self.model.generate_content(prompt)
            # Extract JSON from response
            response_text = response.text.strip()
            if response_text.startswith('```json'):
                response_text = response_text[7:-3]
            elif response_text.startswith('```'):
                response_text = response_text[3:-3]
            
            return json.loads(response_text)
        except Exception as e:
            print(f"Error parsing food entry: {e}")
            return {
                "food": food_text,
                "calories": 0,
                "protein": 0,
                "carbs": 0,
                "fat": 0,
                "confidence": "low"
            }
    
    def generate_daily_summary(self, daily_data: DailyData) -> str:
        """Generate a daily nutritional summary"""
        total_calories = sum(entry.calories for entry in daily_data.entries)
        total_protein = sum(entry.protein for entry in daily_data.entries)
        total_carbs = sum(entry.carbs for entry in daily_data.entries)
        total_fat = sum(entry.fat for entry in daily_data.entries)
        
        remaining_calories = daily_data.targets.calories - total_calories
        remaining_protein = daily_data.targets.protein - total_protein
        remaining_carbs = daily_data.targets.carbs - total_carbs
        remaining_fat = daily_data.targets.fat - total_fat
        
        prompt = f"""
        Generate a friendly daily nutrition summary for {daily_data.date}:
        
        Consumed:
        - Calories: {total_calories:.0f}/{daily_data.targets.calories}
        - Protein: {total_protein:.1f}g/{daily_data.targets.protein}g
        - Carbs: {total_carbs:.1f}g/{daily_data.targets.carbs}g
        - Fat: {total_fat:.1f}g/{daily_data.targets.fat}g
        
        Remaining:
        - Calories: {remaining_calories:.0f}
        - Protein: {remaining_protein:.1f}g
        - Carbs: {remaining_carbs:.1f}g
        - Fat: {remaining_fat:.1f}g
        
        Activity:
        - Steps: {daily_data.activity.steps}
        - Calories burned: {daily_data.activity.calories_burned:.0f}
        
        Provide a concise, encouraging summary with brief insights about their progress.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Error generating daily summary: {e}")
            return f"Daily Summary for {daily_data.date}:\nCalories: {total_calories:.0f}/{daily_data.targets.calories}\nProtein: {total_protein:.1f}g/{daily_data.targets.protein}g"
    
    def suggest_meal(self, daily_data: DailyData, meal_type: str = "dinner") -> str:
        """Suggest a meal based on remaining targets"""
        total_calories = sum(entry.calories for entry in daily_data.entries)
        total_protein = sum(entry.protein for entry in daily_data.entries)
        total_carbs = sum(entry.carbs for entry in daily_data.entries)
        total_fat = sum(entry.fat for entry in daily_data.entries)
        
        remaining_calories = daily_data.targets.calories - total_calories
        remaining_protein = daily_data.targets.protein - total_protein
        remaining_carbs = daily_data.targets.carbs - total_carbs
        remaining_fat = daily_data.targets.fat - total_fat
        
        prompt = f"""
        Suggest a {meal_type} based on these remaining daily targets:
        - Calories: {remaining_calories:.0f}
        - Protein: {remaining_protein:.1f}g
        - Carbs: {remaining_carbs:.1f}g
        - Fat: {remaining_fat:.1f}g
        
        Provide:
        1. A specific meal suggestion with estimated nutrition
        2. Brief cooking instructions (2-3 steps)
        3. Any helpful tips
        
        Keep it practical and achievable for home cooking.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Error suggesting meal: {e}")
            return f"Here's a {meal_type} suggestion based on your remaining targets: A balanced meal with lean protein, vegetables, and whole grains."
    
    def get_recipe_guidance(self, dish_name: str) -> str:
        """Get recipe guidance for a specific dish"""
        prompt = f"""
        Provide a simple recipe for "{dish_name}" with:
        1. Ingredients list (4-6 main ingredients)
        2. Step-by-step cooking instructions (3-4 steps)
        3. Estimated cooking time
        4. Nutritional highlights
        
        Keep it concise and practical for home cooking.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Error getting recipe guidance: {e}")
            return f"Here's a simple recipe for {dish_name}: [Recipe details would be provided]"
    
    def answer_health_question(self, question: str, daily_data: DailyData = None) -> str:
        """Answer general health and nutrition questions"""
        context = ""
        if daily_data:
            total_calories = sum(entry.calories for entry in daily_data.entries)
            context = f"User's current daily intake: {total_calories:.0f} calories"
        
        prompt = f"""
        Answer this health/nutrition question: "{question}"
        
        Context: {context}
        
        Provide a helpful, evidence-based answer. If it's about specific dietary advice, 
        mention that they should consult healthcare professionals for personalized guidance.
        Keep the response concise and suitable for WhatsApp messaging.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Error answering health question: {e}")
            return "I'd be happy to help with your health question. Could you please rephrase it?"
    
    def process_user_message(self, message: str, daily_data: DailyData = None) -> Dict[str, Any]:
        """Process any user message and determine the appropriate response"""
        message_lower = message.lower()
        
        # Check for food entry patterns
        food_patterns = ["ate", "had", "consumed", "1 ", "2 ", "3 ", "4 ", "5 "]
        if any(pattern in message_lower for pattern in food_patterns):
            parsed_food = self.parse_food_entry(message)
            return {
                "type": "food_entry",
                "data": parsed_food,
                "response": f"Added: {parsed_food['food']} ({parsed_food['calories']:.0f} cal, {parsed_food['protein']:.1f}g protein)"
            }
        
        # Check for summary requests
        if any(word in message_lower for word in ["summary", "today", "progress", "how am i"]):
            if daily_data:
                summary = self.generate_daily_summary(daily_data)
                return {
                    "type": "daily_summary",
                    "data": None,
                    "response": summary
                }
        
        # Check for meal suggestions
        if any(word in message_lower for word in ["suggest", "recommend", "what should i eat", "meal"]):
            if daily_data:
                meal_suggestion = self.suggest_meal(daily_data)
                return {
                    "type": "meal_suggestion",
                    "data": None,
                    "response": meal_suggestion
                }
        
        # Check for recipe requests
        if any(word in message_lower for word in ["recipe", "how to cook", "how to make"]):
            recipe = self.get_recipe_guidance(message)
            return {
                "type": "recipe",
                "data": None,
                "response": recipe
            }
        
        # Default to general health question
        answer = self.answer_health_question(message, daily_data)
        return {
            "type": "general_question",
            "data": None,
            "response": answer
        }

# Be Healthy — Intelligent WhatsApp Assistant

A personal health assistant that integrates with WhatsApp to help you track food intake, monitor daily calories and activity, and provide intelligent meal recommendations powered by Google's Gemini AI.

## Features

- 🍎 **Food Logging**: Log food intake with automatic macro calculation
- 📊 **Daily Tracking**: Track calories, protein, carbs, and fat
- 🏃 **Activity Integration**: Sync with Apple HealthKit for steps and calories burned
- 🤖 **AI Recommendations**: Get personalized meal suggestions based on your targets
- 📱 **WhatsApp Interface**: Natural chat interface for easy interaction
- 📈 **Progress Analytics**: Daily and weekly summaries with insights

## Architecture

```
User (WhatsApp) → Meta WhatsApp API → Flask Backend → Gemini AI
                                                      ↓
                                              HealthKit API
                                                      ↓
                                              JSON Data Storage
```

## Quick Start

### 1. Prerequisites

- Python 3.8+
- WhatsApp Business Account
- Google Gemini API key
- Apple Developer Account (for HealthKit integration)

### 2. Installation

```bash
# Clone the repository
git clone <repository-url>
cd be_healthy_assistant

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp env_example.txt .env
# Edit .env with your API keys
```

### 3. Configuration

Create a `.env` file with your API credentials:

```env
# WhatsApp Cloud API
WHATSAPP_ACCESS_TOKEN=your_whatsapp_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_VERIFY_TOKEN=your_verify_token
WHATSAPP_WEBHOOK_URL=https://your-domain.com/webhook

# Gemini API
GEMINI_API_KEY=your_gemini_api_key

# HealthKit (optional for development)
HEALTHKIT_APP_ID=your_healthkit_app_id
HEALTHKIT_APP_SECRET=your_healthkit_app_secret

# Server
FLASK_ENV=development
PORT=5000
```

### 4. Run the Application

```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### Webhook Endpoints
- `GET /webhook` - WhatsApp webhook verification
- `POST /webhook` - Process incoming WhatsApp messages

### Data Endpoints
- `GET /daily-summary/<date>` - Get daily nutrition summary
- `GET /weekly-summary/<start_date>` - Get weekly summary
- `GET /data/<date>` - Get raw daily data
- `DELETE /data/<date>` - Clear daily data

### Action Endpoints
- `POST /add-food` - Add food entry via API
- `POST /suggest-meal` - Get meal suggestion
- `POST /sync-activity/<date>` - Sync activity data

### Utility Endpoints
- `GET /` - Home page
- `GET /health` - Health check

## WhatsApp Integration Setup

### 1. WhatsApp Business API Setup

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app and select "Business"
3. Add WhatsApp product to your app
4. Get your access token and phone number ID
5. Set up webhook URL: `https://your-domain.com/webhook`

### 2. Webhook Configuration

Set your webhook URL to: `https://your-domain.com/webhook`

Verify token: Use the same token as `WHATSAPP_VERIFY_TOKEN` in your `.env`

## Usage Examples

### Food Logging
Send messages like:
- "1 roti"
- "2 eggs with toast"
- "Chicken salad with olive oil"

### Getting Recommendations
- "What should I eat for dinner?"
- "Suggest a healthy lunch"
- "I need more protein today"

### Checking Progress
- "How am I doing today?"
- "Show me my progress"
- "Daily summary"

### Recipe Help
- "How to make grilled chicken?"
- "Recipe for quinoa salad"

## Data Structure

The app stores data in JSON format:

```json
{
  "2024-01-15": {
    "date": "2024-01-15",
    "targets": {
      "calories": 2000,
      "protein": 80,
      "carbs": 250,
      "fat": 55
    },
    "entries": [
      {
        "id": "whatsapp_message_id",
        "timestamp": "2024-01-15T10:30:00",
        "food": "1 roti",
        "calories": 70,
        "protein": 2,
        "carbs": 15,
        "fat": 1
      }
    ],
    "activity": {
      "steps": 8500,
      "calories_burned": 450
    }
  }
}
```

## Development

### Running in Development Mode

```bash
export FLASK_ENV=development
python app.py
```

### Testing with Mock Data

The app includes mock HealthKit integration for development. Set `HEALTHKIT_APP_ID` to "mock" to use mock data.

### API Testing

You can test the API endpoints using curl or Postman:

```bash
# Add food entry
curl -X POST http://localhost:5000/add-food \
  -H "Content-Type: application/json" \
  -d '{"food": "1 apple", "date": "2024-01-15"}'

# Get daily summary
curl http://localhost:5000/daily-summary/2024-01-15

# Get meal suggestion
curl -X POST http://localhost:5000/suggest-meal \
  -H "Content-Type: application/json" \
  -d '{"meal_type": "dinner", "date": "2024-01-15"}'
```

## Deployment

### Using ngrok for Local Testing

1. Install ngrok: `npm install -g ngrok`
2. Run your Flask app: `python app.py`
3. In another terminal: `ngrok http 5000`
4. Use the ngrok URL as your webhook URL

### Production Deployment

1. Deploy to a cloud provider (Heroku, AWS, Google Cloud)
2. Set environment variables in your deployment platform
3. Update webhook URL to your production domain
4. Ensure HTTPS is enabled for webhook security

## Troubleshooting

### Common Issues

1. **Webhook verification fails**: Check that `WHATSAPP_VERIFY_TOKEN` matches your webhook configuration
2. **Gemini API errors**: Verify your `GEMINI_API_KEY` is correct and has sufficient quota
3. **WhatsApp messages not received**: Check webhook URL is accessible and returns 200 status
4. **HealthKit data not syncing**: Ensure proper Apple Developer account setup

### Logs

Check the console output for detailed error messages. The app logs all API interactions and errors.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Open an issue on GitHub

## Roadmap

- [ ] Image recognition for food photos
- [ ] Push notifications for meal reminders
- [ ] Integration with more fitness trackers
- [ ] Advanced analytics and insights
- [ ] Multi-user support
- [ ] Cloud database integration

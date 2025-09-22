# WhatsApp Integration Setup Guide

## 🚀 Quick Start with WhatsApp

Your Be Healthy Assistant is now configured to use **WhatsApp** as the chat interface! Here's how to set it up:

## 📋 Prerequisites

1. **Facebook Developer Account** - [Create here](https://developers.facebook.com/)
2. **WhatsApp Business Account** - You can use a personal number for testing
3. **Domain with HTTPS** - For webhook (use ngrok for local testing)

## 🔧 Step 1: WhatsApp Business API Setup

### 1.1 Create Facebook App

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click **"Create App"**
3. Select **"Business"** as app type
4. Fill in details:
   - **App Name**: "Be Healthy Assistant"
   - **App Contact Email**: your email
   - **Business Account**: Select or create one

### 1.2 Add WhatsApp Product

1. In your app dashboard, click **"Add Product"**
2. Find **"WhatsApp"** and click **"Set up"**
3. Go to **WhatsApp > Getting Started**
4. Add a phone number (you'll need to verify it)
5. Note down your:
   - **Phone Number ID** (e.g., `123456789012345`)
   - **WhatsApp Business Account ID**

### 1.3 Get Access Token

1. In **WhatsApp > Getting Started**
2. Find **"Temporary access token"**
3. Click **"Generate Token"**
4. Copy the token (expires in 24 hours)
5. For production, set up a permanent token

## 🔧 Step 2: Configure Your Environment

Update your `.env` file with WhatsApp credentials:

```env
# WhatsApp Cloud API Configuration
WHATSAPP_ACCESS_TOKEN=your_actual_whatsapp_access_token_here
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id_here
WHATSAPP_VERIFY_TOKEN=your_custom_verify_token_here
WHATSAPP_WEBHOOK_URL=https://your-domain.com/webhook

# Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# HealthKit Configuration (for iOS integration)
HEALTHKIT_APP_ID=mock
HEALTHKIT_APP_SECRET=mock

# Server Configuration
FLASK_ENV=development
PORT=5001
```

## 🔧 Step 3: Set Up Webhook (Local Testing with ngrok)

### 3.1 Install ngrok

```bash
# Using npm (if you have Node.js)
npm install -g ngrok

# Or download from https://ngrok.com/download
```

### 3.2 Start Your Application

```bash
cd /Users/shashwatraj/Desktop/Projects/be_healthy_assistant
source venv/bin/activate
PORT=5001 python app.py
```

### 3.3 Expose with ngrok

In another terminal:

```bash
ngrok http 5001
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

### 3.4 Configure Webhook

1. Go to **WhatsApp > Configuration** in Facebook Developers
2. Set **Webhook URL**: `https://abc123.ngrok.io/webhook`
3. Set **Verify Token**: Use the same token as `WHATSAPP_VERIFY_TOKEN` in your `.env`
4. Subscribe to **`messages`** field
5. Click **"Verify and Save"**

## 🧪 Step 4: Test WhatsApp Integration

### 4.1 Send Test Messages

Send these example messages to your WhatsApp Business number:

**Food Logging:**
- "1 apple"
- "2 eggs with toast"
- "Chicken salad with olive oil"
- "1 cup rice with dal"

**Getting Recommendations:**
- "What should I eat for dinner?"
- "Suggest a healthy lunch"
- "I need more protein today"

**Checking Progress:**
- "How am I doing today?"
- "Show me my progress"
- "Daily summary"

**Recipe Help:**
- "How to make grilled chicken?"
- "Recipe for quinoa salad"

### 4.2 Monitor Logs

Watch your Flask application console for incoming messages and responses.

## 📱 WhatsApp Message Types Supported

### Text Messages
- **Food entries**: "1 roti", "2 eggs", "chicken salad"
- **Queries**: "What should I eat?", "How am I doing?"
- **Commands**: "Daily summary", "Show progress"

### Image Messages
- **Food photos**: Currently acknowledged but not analyzed
- **Future enhancement**: Image recognition for food items

## 🔧 Step 5: Production Deployment

### 5.1 Deploy to Cloud

Popular options:
- **Heroku**: Easy deployment
- **AWS**: More control
- **Google Cloud**: Good integration
- **DigitalOcean**: Simple VPS

### 5.2 Update Webhook URL

1. Get your production URL: `https://your-app-name.herokuapp.com`
2. Update WhatsApp webhook to: `https://your-app-name.herokuapp.com/webhook`
3. Verify the webhook

### 5.3 Set Environment Variables

In your deployment platform, set:
- `WHATSAPP_ACCESS_TOKEN`
- `WHATSAPP_PHONE_NUMBER_ID`
- `WHATSAPP_VERIFY_TOKEN`
- `GEMINI_API_KEY`

## 🚨 Troubleshooting

### Common Issues

1. **Webhook verification fails**
   - Check that `WHATSAPP_VERIFY_TOKEN` matches your webhook configuration
   - Ensure your server is accessible via HTTPS

2. **Messages not received**
   - Verify webhook URL is correct
   - Check server logs for errors
   - Ensure WhatsApp number is verified

3. **API errors**
   - Verify access token is correct
   - Check token expiration (temporary tokens expire in 24 hours)
   - Ensure proper permissions are set

### Debug Mode

Enable debug mode for detailed logging:

```bash
export FLASK_ENV=development
PORT=5001 python app.py
```

## 📊 WhatsApp API Endpoints

Your application exposes these endpoints:

- `GET /webhook` - Webhook verification
- `POST /webhook` - Process incoming WhatsApp messages
- `GET /health` - Health check
- `GET /daily-summary/<date>` - Get daily summary
- `POST /add-food` - Add food entry via API
- `POST /suggest-meal` - Get meal suggestion

## 🎯 Example WhatsApp Conversation

```
User: "1 apple"
Bot: "Added: 1 apple (95 cal, 0.5g protein)"

User: "What should I eat for dinner?"
Bot: "Here's a dinner suggestion based on your remaining targets:
      Grilled salmon with quinoa and steamed broccoli
      - Calories: ~450
      - Protein: ~35g
      - Carbs: ~40g
      - Fat: ~15g
      
      Cooking instructions:
      1. Season salmon with herbs and lemon
      2. Grill for 4-5 minutes per side
      3. Serve with quinoa and steamed broccoli"

User: "How am I doing today?"
Bot: "Daily Summary for 2025-09-22:
      Calories: 545/2000 (73% remaining)
      Protein: 35.5g/80g (44g remaining)
      Carbs: 45g/250g (205g remaining)
      Fat: 20g/55g (35g remaining)
      
      Steps: 11,080
      Calories burned: 723
      
      Great progress! You have room for a nutritious dinner."
```

## 🔄 Next Steps

1. **Get your API keys** and update the `.env` file
2. **Test locally** with ngrok
3. **Deploy to production** when ready
4. **Share your WhatsApp number** with users
5. **Monitor usage** and gather feedback

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Review the server logs
3. Test individual components
4. Consult WhatsApp Business API documentation

Your Be Healthy WhatsApp Assistant is ready to help users track their nutrition and get personalized health recommendations! 🎉

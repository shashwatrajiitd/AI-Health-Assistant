# Setup Guide for Be Healthy WhatsApp Assistant

This guide will walk you through setting up the Be Healthy WhatsApp Assistant step by step.

## Prerequisites

Before you begin, ensure you have:

1. **Python 3.8+** installed on your system
2. **WhatsApp Business Account** (or access to WhatsApp Business API)
3. **Google Cloud Account** with Gemini API access
4. **Apple Developer Account** (optional, for HealthKit integration)
5. **Domain with HTTPS** (for webhook, or use ngrok for testing)

## Step 1: WhatsApp Business API Setup

### 1.1 Create Facebook App

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click "Create App"
3. Select "Business" as the app type
4. Fill in app details:
   - App Name: "Be Healthy Assistant"
   - App Contact Email: your email
   - Business Account: Select or create one

### 1.2 Add WhatsApp Product

1. In your app dashboard, click "Add Product"
2. Find "WhatsApp" and click "Set up"
3. Go to WhatsApp > Getting Started
4. Add a phone number (you'll need to verify it)
5. Note down your:
   - **Phone Number ID**
   - **WhatsApp Business Account ID**

### 1.3 Get Access Token

1. In WhatsApp > Getting Started
2. Find "Temporary access token"
3. Click "Generate Token"
4. Copy the token (it expires in 24 hours)
5. For production, set up a permanent token

### 1.4 Set Up Webhook

1. In WhatsApp > Configuration
2. Set Webhook URL: `https://your-domain.com/webhook`
3. Set Verify Token: `your_custom_verify_token` (remember this)
4. Subscribe to `messages` field
5. Click "Verify and Save"

## Step 2: Google Gemini API Setup

### 2.1 Enable Gemini API

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API Key"
4. Create a new API key
5. Copy the API key

### 2.2 Test API Access

You can test the API key using the Google AI Studio interface or with a simple Python script.

## Step 3: Apple HealthKit Setup (Optional)

### 3.1 Create App ID

1. Go to [Apple Developer Portal](https://developer.apple.com/)
2. Navigate to Certificates, Identifiers & Profiles
3. Create a new App ID
4. Enable HealthKit capability

### 3.2 Configure HealthKit

1. In your app's capabilities, enable HealthKit
2. Note down your App ID and App Secret
3. For development, you can use the mock integration

## Step 4: Application Setup

### 4.1 Clone and Install

```bash
# Navigate to your projects directory
cd /Users/shashwatraj/Desktop/Projects

# The project is already created, navigate to it
cd be_healthy_assistant

# Install dependencies
pip install -r requirements.txt
```

### 4.2 Environment Configuration

```bash
# Copy the example environment file
cp env_example.txt .env

# Edit the .env file with your credentials
nano .env
```

Fill in your `.env` file:

```env
# WhatsApp Cloud API
WHATSAPP_ACCESS_TOKEN=your_actual_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_VERIFY_TOKEN=your_custom_verify_token
WHATSAPP_WEBHOOK_URL=https://your-domain.com/webhook

# Gemini API
GEMINI_API_KEY=your_gemini_api_key

# HealthKit (optional)
HEALTHKIT_APP_ID=mock
HEALTHKIT_APP_SECRET=mock

# Server
FLASK_ENV=development
PORT=5000
```

## Step 5: Local Testing with ngrok

### 5.1 Install ngrok

```bash
# Using npm (if you have Node.js)
npm install -g ngrok

# Or download from https://ngrok.com/download
```

### 5.2 Start the Application

```bash
# Terminal 1: Start the Flask app
python app.py
```

### 5.3 Expose with ngrok

```bash
# Terminal 2: Expose local server
ngrok http 5000
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

### 5.4 Update Webhook URL

1. Go back to WhatsApp Configuration
2. Update Webhook URL to: `https://abc123.ngrok.io/webhook`
3. Click "Verify and Save"

## Step 6: Testing

### 6.1 Test the API

```bash
# Run the test script
python test_app.py
```

### 6.2 Test WhatsApp Integration

1. Send a message to your WhatsApp Business number
2. Try these example messages:
   - "1 apple"
   - "2 eggs with toast"
   - "What should I eat for dinner?"
   - "How am I doing today?"

### 6.3 Check Logs

Monitor the Flask app console for incoming messages and responses.

## Step 7: Production Deployment

### 7.1 Choose a Hosting Platform

Popular options:
- **Heroku**: Easy deployment, free tier available
- **AWS**: More control, scalable
- **Google Cloud**: Good integration with Gemini
- **DigitalOcean**: Simple VPS option

### 7.2 Deploy to Heroku (Example)

```bash
# Install Heroku CLI
# Create Procfile
echo "web: python app.py" > Procfile

# Initialize git repository
git init
git add .
git commit -m "Initial commit"

# Create Heroku app
heroku create your-app-name

# Set environment variables
heroku config:set WHATSAPP_ACCESS_TOKEN=your_token
heroku config:set WHATSAPP_PHONE_NUMBER_ID=your_id
heroku config:set WHATSAPP_VERIFY_TOKEN=your_token
heroku config:set GEMINI_API_KEY=your_key

# Deploy
git push heroku main
```

### 7.3 Update Webhook URL

1. Get your production URL: `https://your-app-name.herokuapp.com`
2. Update WhatsApp webhook to: `https://your-app-name.herokuapp.com/webhook`
3. Verify the webhook

## Troubleshooting

### Common Issues

1. **Webhook verification fails**
   - Check that `WHATSAPP_VERIFY_TOKEN` matches your webhook configuration
   - Ensure your server is accessible via HTTPS

2. **Messages not received**
   - Verify webhook URL is correct
   - Check server logs for errors
   - Ensure WhatsApp number is verified

3. **Gemini API errors**
   - Verify API key is correct
   - Check API quota and billing
   - Test API key in Google AI Studio

4. **HealthKit data not syncing**
   - For development, use mock integration
   - For production, ensure proper Apple Developer setup

### Debug Mode

Enable debug mode for detailed logging:

```bash
export FLASK_ENV=development
python app.py
```

### Logs and Monitoring

- Check Flask console output for errors
- Use `heroku logs --tail` for Heroku deployment
- Monitor API usage in Google Cloud Console

## Security Considerations

1. **Environment Variables**: Never commit `.env` file to version control
2. **API Keys**: Rotate keys regularly
3. **Webhook Security**: Use HTTPS and verify tokens
4. **Data Privacy**: Consider data encryption for sensitive health data

## Next Steps

1. **Customize Responses**: Modify the Gemini prompts for your specific needs
2. **Add Features**: Implement image recognition, push notifications
3. **Scale**: Consider database migration for multiple users
4. **Analytics**: Add usage tracking and insights

## Support

If you encounter issues:

1. Check the troubleshooting section
2. Review the logs for error messages
3. Test individual components (API, webhook, etc.)
4. Consult the official documentation for each service

## Additional Resources

- [WhatsApp Business API Documentation](https://developers.facebook.com/docs/whatsapp)
- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Apple HealthKit Documentation](https://developer.apple.com/documentation/healthkit)
- [Flask Documentation](https://flask.palletsprojects.com/)

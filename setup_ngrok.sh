#!/bin/bash

echo "🚀 Setting up ngrok for WhatsApp webhook..."
echo ""

# Start ngrok in background
echo "Starting ngrok on port 5002..."
ngrok http 5002 > /dev/null 2>&1 &
NGROK_PID=$!

# Wait for ngrok to start
echo "Waiting for ngrok to start..."
sleep 5

# Get the ngrok URL
echo "Getting ngrok URL..."
NGROK_URL=$(curl -s http://localhost:4040/api/tunnels | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    if data['tunnels']:
        print(data['tunnels'][0]['public_url'])
    else:
        print('ERROR: No tunnels found')
except:
    print('ERROR: Could not get ngrok URL')
")

if [[ $NGROK_URL == ERROR* ]]; then
    echo "❌ Could not get ngrok URL automatically"
    echo "Please run 'ngrok http 5002' in another terminal and copy the HTTPS URL"
    echo "Then update your .env file with: WHATSAPP_WEBHOOK_URL=https://your-ngrok-url.ngrok.io/webhook"
else
    echo "✅ ngrok URL: $NGROK_URL"
    echo ""
    echo "📝 Update your .env file with this webhook URL:"
    echo "WHATSAPP_WEBHOOK_URL=$NGROK_URL/webhook"
    echo ""
    echo "🔧 To update your .env file, run:"
    echo "sed -i '' 's|WHATSAPP_WEBHOOK_URL=.*|WHATSAPP_WEBHOOK_URL=$NGROK_URL/webhook|' .env"
    echo ""
    echo "📱 Then set up your WhatsApp webhook at:"
    echo "https://developers.facebook.com/apps/"
    echo ""
    echo "Webhook URL: $NGROK_URL/webhook"
    echo "Verify Token: be_healthy_verify_2024"
fi

echo ""
echo "🎉 Your Flask app is running on port 5002"
echo "📱 Test your webhook at: $NGROK_URL/webhook"

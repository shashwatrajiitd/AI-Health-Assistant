# 🚀 Quick Start Guide - Be Healthy WhatsApp Assistant

## ✅ **Setup Complete!**

Your test data has been cleared and you're ready to start fresh with your own data.

## 🎯 **Next Steps:**

### **1. Set Up Your Personal Targets**
Run the setup script to configure your nutrition goals:

```bash
cd /Users/shashwatraj/Desktop/Projects/be_healthy_assistant
source venv/bin/activate
python setup_personal_data.py
```

Choose option **2** to initialize today's data with your personal targets.

### **2. Start Your Health Assistant**
Make sure your Flask server is running:

```bash
# In one terminal
source venv/bin/activate
PORT=500 python app.py

# In another terminal (if not already running)
ngrok http 500
```

### **3. Test with WhatsApp**
Send messages to your WhatsApp number:

**Food Logging:**
- "1 apple"
- "2 eggs with toast"
- "Chicken salad with olive oil"
- "1 cup rice with dal"

**Get Recommendations:**
- "What should I eat for dinner?"
- "Suggest a healthy lunch"
- "I need more protein today"

**Check Progress:**
- "How am I doing today?"
- "Show me my progress"
- "Daily summary"

**Recipe Help:**
- "How to make grilled chicken?"
- "Recipe for quinoa salad"

## 📊 **Your Data:**

- **Backup**: Test data saved as `health_data_backup.json`
- **Current**: Clean data in `health_data.json`
- **Targets**: Default 2000 calories, 80g protein, 250g carbs, 55g fat
- **Customize**: Use `setup_personal_data.py` to set your own targets

## 🔧 **Useful Commands:**

```bash
# View current data
python -c "from data_models import DataManager; dm = DataManager(); print(dm.data)"

# Test API endpoints
curl http://localhost:500/
curl http://localhost:500/health

# Test webhook
curl "https://your-ngrok-url.ngrok.io/webhook?hub.mode=subscribe&hub.verify_token=be_healthy_verify_2024&hub.challenge=test"
```

## 📱 **WhatsApp Integration Status:**

- ✅ **Webhook URL**: `https://a7d965f10a92.ngrok-free.app/webhook`
- ✅ **Verify Token**: `be_healthy_verify_2024`
- ✅ **Phone Number ID**: `768851169653109`
- ✅ **Access Token**: Configured
- ⏳ **Gemini API**: Add your API key to `.env`

## 🎉 **You're Ready!**

Your Be Healthy WhatsApp Assistant is now clean and ready for your personal use. Start by setting up your targets and then begin logging your meals via WhatsApp!

**Happy healthy tracking! 🥗📱**

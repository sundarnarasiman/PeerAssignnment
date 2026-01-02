# Perplexity AI Setup Guide

## ✅ Project Successfully Migrated to Perplexity AI!

Your Sakila Migration Analyzer now uses **Perplexity AI** instead of Google Gemini.

## 🎯 What Changed

1. **LLM Provider**: Google Gemini → Perplexity AI (Llama 3.1)
2. **Model**: `llama-3.1-sonar-large-128k-online` (128k context window!)
3. **API Integration**: Uses OpenAI-compatible API
4. **Dependencies**: Installed `langchain-openai` package

## 🔑 Get Your Perplexity API Key

### Step 1: Sign Up
Visit: https://www.perplexity.ai/

### Step 2: Get API Key
1. Go to: https://www.perplexity.ai/settings/api
2. Click "Generate" button
3. Copy your API key (starts with `pplx-...`)

### Step 3: Add to .env File
```bash
cd ~/Documents/PeerIslands/SakilaProject/ai-code-analyzer
nano .env
```

Replace `pplx-your_api_key_here` with your actual API key:
```
PERPLEXITY_API_KEY=pplx-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## 💰 Perplexity Pricing

- **Free Credits**: $5 for new users
- **Pay-as-you-go**: ~$1 per million tokens
- **No credit card**: Required to start with free credits

## 🚀 Run the Analyzer

```bash
cd ai-code-analyzer
source venv/bin/activate
python src/main.py
```

## 📊 Available Models

You can change the model in `src/config.py`:

```python
PERPLEXITY_MODEL = "llama-3.1-sonar-large-128k-online"  # Best quality (current)
# PERPLEXITY_MODEL = "llama-3.1-sonar-small-128k-online"  # Faster, cheaper
# PERPLEXITY_MODEL = "llama-3.1-8b-instruct"  # Offline, fast
# PERPLEXITY_MODEL = "llama-3.1-70b-instruct"  # Offline, quality
```

## ✨ Benefits of Perplexity

✅ **128k Context Window** - Can analyze large files  
✅ **$5 Free Credits** - No credit card needed  
✅ **Fast Response** - Quick analysis  
✅ **Llama 3.1** - High-quality open model  
✅ **Online Models** - Can access web for latest info  

## 🎉 Ready to Use!

Once you add your API key, run:
```bash
python src/main.py
```

The analyzer will generate a comprehensive migration report in the `reports/` directory!

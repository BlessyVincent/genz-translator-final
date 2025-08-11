# 🤖 Gen-Z Translator Agent

A modern Streamlit app that translates Gen-Z slang into formal English using OpenAI's GPT model.

## ✨ Features

- 🤖 **AI-Powered Translation**: Uses OpenAI's GPT-3.5-turbo for intelligent translation
- 📚 **Built-in Slang Dictionary**: Pre-loaded with common Gen-Z terms
- 🚀 **Quick Examples**: Try sample phrases with one click
- 💫 **Modern UI**: Beautiful gradient design with responsive layout
- ☁️ **Cloud Ready**: Optimized for Streamlit Cloud deployment

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/BlessyVincent/genz-translator-final.git
   cd genz-translator-final
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

### Streamlit Cloud Deployment

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io/)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository and branch
   - Set the main file path to: `app.py`
   - Click "Deploy"

3. **Configure Environment Variables**
   - In your app settings on Streamlit Cloud
   - Add environment variable:
     - **Key**: `OPENAI_API_KEY`
     - **Value**: Your OpenAI API key

## 📁 Project Structure

```
genz-translator-final/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── slang_dict.json    # Gen-Z slang dictionary
├── translator.py       # Translation logic module
├── .streamlit/        # Streamlit configuration
│   └── config.toml
├── raw/               # Raw data files
│   └── input.txt
└── README.md          # This file
```

## 🔧 Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)

### Streamlit Configuration

The app is configured via `.streamlit/config.toml`:
- Custom theme colors
- Server settings optimized for deployment
- Disabled development mode for production

## 🎯 Usage Examples

Try these Gen-Z phrases:
- "that's lowkey fire fr fr" → "That's secretly great, for real, for real"
- "bruh stop cappin" → "Brother, stop lying"
- "yo that movie hits different" → "That movie is really special"
- "that food was mad good, no cap" → "That food was really good, seriously"

## 🛠️ Dependencies

- **streamlit**: Web app framework
- **openai**: OpenAI API client
- **langchain**: LLM framework
- **python-dotenv**: Environment variable management
- **pydantic**: Data validation

## 🔒 Security Notes

- Never commit your API keys to version control
- Use environment variables for sensitive data
- The app includes error handling for missing API keys

## 🚀 Deployment Checklist

Before deploying to Streamlit Cloud:

- [ ] All files are committed to GitHub
- [ ] `requirements.txt` is up to date
- [ ] `.streamlit/config.toml` is configured
- [ ] OpenAI API key is ready
- [ ] App runs locally without errors

## 📞 Support

If you encounter issues:
1. Check that your OpenAI API key is valid
2. Ensure all dependencies are installed
3. Verify the slang dictionary file exists
4. Check Streamlit Cloud logs for errors

## 🎨 Customization

You can customize the app by:
- Adding more slang terms to `slang_dict.json`
- Modifying the UI styling in `app.py`
- Changing the prompt template for different translation styles
- Adding new features like translation history

---

**Built with ❤️ using Streamlit and OpenAI**

---

## 🔗 Repository Links

- **GitHub Repository**: [https://github.com/BlessyVincent/genz-translator-final](https://github.com/BlessyVincent/genz-translator-final)
- **Live Demo**: [Coming Soon - Deploy on Streamlit Cloud]

## 📝 License

This project is open source and available under the [MIT License](LICENSE). 
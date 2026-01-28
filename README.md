# 🔐 Core Encryptor

A beautiful, web-based encryption tool with multi-theme support built using Python Flask and Fernet symmetric encryption.

![Core Encryptor](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🔒 **Secure Fernet Encryption** - Industry-standard symmetric encryption
- 🎨 **4 Beautiful Themes** - Dark, Light, Ocean, and Forest themes
- 🔑 **Key Management** - Generate, copy, and load encryption keys
- 💾 **Persistent Storage** - Keys saved in browser localStorage
- 📱 **Mobile Responsive** - Works perfectly on all devices
- 🎯 **User-Friendly Interface** - Clean, modern, app-like design
- 📋 **Copy to Clipboard** - One-click copy functionality
- ⚡ **Real-time Results** - Instant encryption/decryption

## 🚀 Live Demo

Visit the live app: [Core Encryptor]([https://your-app-url.onrender.com](https://core-encryptor.onrender.com))

## 📸 Screenshots

### Dark Theme
Modern purple dark theme for comfortable viewing

### Light Theme
Clean and professional light theme

### Ocean Theme
Cyberpunk-inspired blue theme

### Forest Theme
Nature-inspired green theme

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Encryption**: Cryptography (Fernet)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Deployment**: Render

## 🔧 Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Local Setup

1. **Clone the repository**
```bash
git clone https://github.com/sahilpanghal/core-encryptor-web-app.git
cd core-encryptor-web-app
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python encryption_app.py
```

4. **Open your browser**
Navigate to `http://127.0.0.1:5000`

## 📖 How to Use

1. **Generate/Load Key**
   - A key is automatically generated when you first open the app
   - Click "Copy Key" to save your encryption key
   - Use "Load Key" to use a previously saved key
   - Click "New Key" to generate a fresh key

2. **Encrypt a Message**
   - Type your message in the "Encrypt Message" text area
   - Click "🔒 Encrypt Message"
   - Copy the encrypted result

3. **Decrypt a Message**
   - Paste the encrypted message in the "Decrypt Message" area
   - Make sure you're using the correct encryption key
   - Click "🔓 Decrypt Message"
   - View your decrypted message

4. **Change Themes**
   - Use the theme dropdown in the top-right corner
   - Choose from Dark, Light, Ocean, or Forest themes

## 🔐 Security Notes

- **Key Storage**: Encryption keys are stored in your browser's localStorage
- **Never share your encryption key** - Anyone with your key can decrypt your messages
- **Key Loss**: If you lose your key, encrypted messages cannot be recovered
- **Local Only**: All encryption/decryption happens on the server - use HTTPS in production

## 🌐 Deployment

This app is deployed on [Render](https://render.com).

### Deploy Your Own

1. Fork this repository
2. Sign up for [Render](https://render.com)
3. Create a new Web Service
4. Connect your GitHub repository
5. Render will automatically detect the `requirements.txt` and deploy

### Environment Variables
No environment variables required for basic deployment.

## 📁 Project Structure

```
core-encryptor-web-app/
│
├── encryption_app.py      # Main Flask application
├── try.py                 # Original CLI encryption tool
├── requirements.txt       # Python dependencies
├── pyrightconfig.json     # Python IDE configuration
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Sahil Panghal**

- GitHub: [@sahilpanghal](https://github.com/sahilpanghal)
- Repository: [core-encryptor-web-app](https://github.com/sahilpanghal/core-encryptor-web-app)

## 🙏 Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Encryption by [Cryptography](https://cryptography.io/)
- Inspired by modern web design principles

## ⚠️ Disclaimer

This tool is for educational and personal use. For production-level encryption needs, please consult security professionals and use established security protocols.

---

**Made with ❤️ by Sahil Panghal**

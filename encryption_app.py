from cryptography.fernet import Fernet
from flask import Flask, render_template_string, request, jsonify, session
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)


class MessageEncryptor:
    def __init__(self, key=None):
        if key:
            self.key = key
        else:
            self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
    
    def get_key(self):
        return self.key
    
    def encrypt_message(self, message):
        if isinstance(message, str):
            message = message.encode()
        encrypted = self.cipher.encrypt(message)
        return encrypted
    
    def decrypt_message(self, encrypted_message):
        decrypted = self.cipher.decrypt(encrypted_message)
        return decrypted.decode()


HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🔐 Core Encryptor - Encryption Tool</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            transition: all 0.3s ease;
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 800px;
            margin: 0 auto;
        }

        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            flex-wrap: wrap;
            gap: 15px;
        }

        .title {
            font-size: 2em;
            font-weight: bold;
        }

        .theme-selector {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .theme-selector select {
            padding: 8px 15px;
            border-radius: 8px;
            border: 2px solid;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .card {
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 20px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
        }

        .card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
        }

        .card-title {
            font-size: 1.3em;
            font-weight: bold;
            margin-bottom: 15px;
        }

        .input-group {
            margin-bottom: 15px;
        }

        input[type="text"], textarea {
            width: 100%;
            padding: 12px;
            border-radius: 8px;
            border: 2px solid;
            font-size: 14px;
            font-family: inherit;
            resize: vertical;
            transition: all 0.3s ease;
        }

        textarea {
            min-height: 120px;
            font-family: 'Courier New', monospace;
        }

        input[type="text"]:focus, textarea:focus {
            outline: none;
            transform: scale(1.01);
        }

        .button-group {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }

        button {
            padding: 12px 24px;
            border: none;
            border-radius: 10px;
            font-size: 15px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }

        button:active {
            transform: translateY(0);
        }

        .btn-primary {
            font-size: 16px;
            padding: 14px 28px;
        }

        .result-box {
            padding: 15px;
            border-radius: 8px;
            margin-top: 15px;
            font-family: 'Courier New', monospace;
            word-wrap: break-word;
            max-height: 200px;
            overflow-y: auto;
            border: 2px solid;
        }

        .notification {
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 25px;
            border-radius: 10px;
            font-weight: bold;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
            z-index: 1000;
            animation: slideIn 0.3s ease;
            display: none;
        }

        @keyframes slideIn {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }

        /* Theme Styles */
        body[data-theme="dark"] {
            background: linear-gradient(135deg, #1e1e2e 0%, #2d2d44 100%);
            color: #cdd6f4;
        }

        body[data-theme="dark"] .card {
            background: #313244;
            border: 2px solid #45475a;
        }

        body[data-theme="dark"] input, body[data-theme="dark"] textarea, body[data-theme="dark"] select {
            background: #45475a;
            color: #cdd6f4;
            border-color: #585b70;
        }

        body[data-theme="dark"] button {
            background: #89b4fa;
            color: #1e1e2e;
        }

        body[data-theme="dark"] button:hover {
            background: #b4befe;
        }

        body[data-theme="dark"] .result-box {
            background: #45475a;
            border-color: #585b70;
        }

        body[data-theme="dark"] .title {
            color: #f38ba8;
        }

        /* Light Theme */
        body[data-theme="light"] {
            background: linear-gradient(135deg, #eff1f5 0%, #dce0e8 100%);
            color: #4c4f69;
        }

        body[data-theme="light"] .card {
            background: #ffffff;
            border: 2px solid #ccd0da;
        }

        body[data-theme="light"] input, body[data-theme="light"] textarea, body[data-theme="light"] select {
            background: #e6e9ef;
            color: #4c4f69;
            border-color: #bcc0cc;
        }

        body[data-theme="light"] button {
            background: #1e66f5;
            color: #ffffff;
        }

        body[data-theme="light"] button:hover {
            background: #7287fd;
        }

        body[data-theme="light"] .result-box {
            background: #e6e9ef;
            border-color: #bcc0cc;
        }

        body[data-theme="light"] .title {
            color: #d20f39;
        }

        /* Ocean Theme */
        body[data-theme="ocean"] {
            background: linear-gradient(135deg, #0f1419 0%, #1a2332 100%);
            color: #e6e1cf;
        }

        body[data-theme="ocean"] .card {
            background: #1f2430;
            border: 2px solid #2d3848;
        }

        body[data-theme="ocean"] input, body[data-theme="ocean"] textarea, body[data-theme="ocean"] select {
            background: #232834;
            color: #e6e1cf;
            border-color: #3d4a5c;
        }

        body[data-theme="ocean"] button {
            background: #39bae6;
            color: #0f1419;
        }

        body[data-theme="ocean"] button:hover {
            background: #73d0ff;
        }

        body[data-theme="ocean"] .result-box {
            background: #232834;
            border-color: #3d4a5c;
        }

        body[data-theme="ocean"] .title {
            color: #ff3333;
        }

        /* Forest Theme */
        body[data-theme="forest"] {
            background: linear-gradient(135deg, #1a1f1a 0%, #2a332a 100%);
            color: #d4d7d6;
        }

        body[data-theme="forest"] .card {
            background: #252b25;
            border: 2px solid #3a443a;
        }

        body[data-theme="forest"] input, body[data-theme="forest"] textarea, body[data-theme="forest"] select {
            background: #2f362f;
            color: #d4d7d6;
            border-color: #4a554a;
        }

        body[data-theme="forest"] button {
            background: #6fae6e;
            color: #1a1f1a;
        }

        body[data-theme="forest"] button:hover {
            background: #8cc98b;
        }

        body[data-theme="forest"] .result-box {
            background: #2f362f;
            border-color: #4a554a;
        }

        body[data-theme="forest"] .title {
            color: #e67e80;
        }

        @media (max-width: 600px) {
            .header {
                flex-direction: column;
                align-items: flex-start;
            }

            .title {
                font-size: 1.5em;
            }

            .button-group {
                flex-direction: column;
            }

            button {
                width: 100%;
            }
        }

        .footer {
            position: fixed;
            bottom: 15px;
            right: 20px;
            font-size: 11px;
            opacity: 0.6;
            transition: opacity 0.3s ease;
        }

        .footer:hover {
            opacity: 1;
        }
    </style>
</head>
<body data-theme="dark">
    <div class="notification" id="notification"></div>
    
    <div class="container">
        <div class="header">
            <div class="title">🔐 Core Encryptor</div>
            <div class="theme-selector">
                <label>Theme:</label>
                <select id="themeSelect" onchange="changeTheme()">
                    <option value="dark" selected>Dark</option>
                    <option value="light">Light</option>
                    <option value="ocean">Ocean</option>
                    <option value="forest">Forest</option>
                </select>
            </div>
        </div>

        <!-- Key Management Card -->
        <div class="card">
            <div class="card-title">🔑 Encryption Key</div>
            <div class="input-group">
                <input type="text" id="keyInput" placeholder="Your encryption key..." readonly>
            </div>
            <div class="button-group">
                <button onclick="copyKey()">📋 Copy Key</button>
                <button onclick="generateNewKey()">🔄 New Key</button>
                <button onclick="loadKey()">📥 Load Key</button>
            </div>
        </div>

        <!-- Encryption Card -->
        <div class="card">
            <div class="card-title">✍️ Encrypt Message</div>
            <div class="input-group">
                <textarea id="encryptInput" placeholder="Enter your message to encrypt..."></textarea>
            </div>
            <button class="btn-primary" onclick="encryptMessage()">🔒 Encrypt Message</button>
            <div id="encryptResult" class="result-box" style="display: none;"></div>
        </div>

        <!-- Decryption Card -->
        <div class="card">
            <div class="card-title">🔓 Decrypt Message</div>
            <div class="input-group">
                <textarea id="decryptInput" placeholder="Paste encrypted message here..."></textarea>
            </div>
            <button class="btn-primary" onclick="decryptMessage()">🔓 Decrypt Message</button>
            <div id="decryptResult" class="result-box" style="display: none;"></div>
        </div>
    </div>

    <div class="footer">Made by Sahil Panghal</div>

    <script>
        // Initialize with a new key or load from localStorage
        window.onload = function() {
            const savedKey = localStorage.getItem('encryptionKey');
            if (savedKey) {
                document.getElementById('keyInput').value = savedKey;
                // Load the key to session
                fetch('/load_key', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ key: savedKey })
                });
            } else {
                generateNewKey();
            }
        };

        function changeTheme() {
            const theme = document.getElementById('themeSelect').value;
            document.body.setAttribute('data-theme', theme);
            localStorage.setItem('theme', theme);
        }

        // Load saved theme
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme) {
            document.body.setAttribute('data-theme', savedTheme);
            document.getElementById('themeSelect').value = savedTheme;
        }

        function showNotification(message, isSuccess = true) {
            const notification = document.getElementById('notification');
            notification.textContent = message;
            notification.style.background = isSuccess ? '#a6e3a1' : '#f38ba8';
            notification.style.color = '#1e1e2e';
            notification.style.display = 'block';
            
            setTimeout(() => {
                notification.style.display = 'none';
            }, 3000);
        }

        async function generateNewKey() {
            const response = await fetch('/generate_key', { method: 'POST' });
            const data = await response.json();
            if (data.success) {
                document.getElementById('keyInput').value = data.key;
                // Store key in localStorage as backup
                localStorage.setItem('encryptionKey', data.key);
                showNotification('✅ New key generated!');
            }
        }

        function copyKey() {
            const keyInput = document.getElementById('keyInput');
            keyInput.select();
            document.execCommand('copy');
            showNotification('📋 Key copied to clipboard!');
        }

        function loadKey() {
            const key = prompt('Enter your encryption key:');
            if (key) {
                fetch('/load_key', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ key: key })
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        document.getElementById('keyInput').value = key;
                        localStorage.setItem('encryptionKey', key);
                        showNotification('✅ Key loaded successfully!');
                    } else {
                        showNotification('❌ ' + data.error, false);
                    }
                });
            }
        }

        async function encryptMessage() {
            const message = document.getElementById('encryptInput').value;
            if (!message.trim()) {
                showNotification('⚠️ Please enter a message to encrypt', false);
                return;
            }

            const key = document.getElementById('keyInput').value || localStorage.getItem('encryptionKey');
            const response = await fetch('/encrypt', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: message, key: key })
            });

            const data = await response.json();
            if (data.success) {
                const resultBox = document.getElementById('encryptResult');
                resultBox.textContent = data.encrypted;
                resultBox.style.display = 'block';
                showNotification('🔒 Message encrypted!');
            } else {
                showNotification('❌ ' + data.error, false);
            }
        }

        async function decryptMessage() {
            const encrypted = document.getElementById('decryptInput').value;
            if (!encrypted.trim()) {
                showNotification('⚠️ Please enter an encrypted message', false);
                return;
            }

            const key = document.getElementById('keyInput').value || localStorage.getItem('encryptionKey');
            const response = await fetch('/decrypt', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ encrypted: encrypted, key: key })
            });

            const data = await response.json();
            if (data.success) {
                const resultBox = document.getElementById('decryptResult');
                resultBox.textContent = data.decrypted;
                resultBox.style.display = 'block';
                showNotification('🔓 Message decrypted!');
            } else {
                showNotification('❌ ' + data.error, false);
            }
        }
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/generate_key', methods=['POST'])
def generate_key():
    encryptor = MessageEncryptor()
    key = encryptor.get_key().decode()
    session['key'] = key
    session.modified = True
    return jsonify({'key': key, 'success': True})


@app.route('/load_key', methods=['POST'])
def load_key():
    try:
        data = request.json
        key = data.get('key', '').strip()
        encryptor = MessageEncryptor(key=key.encode())
        session['key'] = key
        session.modified = True
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/encrypt', methods=['POST'])
def encrypt():
    try:
        data = request.json
        message = data.get('message', '')
        key = data.get('key', '') or session.get('key', '')
        
        if not key:
            return jsonify({'success': False, 'error': 'No key set. Please generate or load a key first.'})
        
        # Update session with the key
        session['key'] = key
        session.modified = True
        
        encryptor = MessageEncryptor(key=key.encode())
        encrypted = encryptor.encrypt_message(message).decode()
        return jsonify({'success': True, 'encrypted': encrypted})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/decrypt', methods=['POST'])
def decrypt():
    try:
        data = request.json
        encrypted = data.get('encrypted', '')
        key = data.get('key', '') or session.get('key', '')
        
        if not key:
            return jsonify({'success': False, 'error': 'No key set. Please generate or load a key first.'})
        
        # Update session with the key
        session['key'] = key
        session.modified = True
        
        encryptor = MessageEncryptor(key=key.encode())
        decrypted = encryptor.decrypt_message(encrypted.encode())
        return jsonify({'success': True, 'decrypted': decrypted})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    
    print("\n" + "="*60)
    print("🔐 Core Encryptor - Web Encryption Tool")
    print("="*60)
    print("\n✨ Server starting...")
    print(f"📱 Running on port: {port}")
    print("\n💡 Features:")
    print("   • 4 Beautiful themes (Dark, Light, Ocean, Forest)")
    print("   • Secure Fernet encryption")
    print("   • Copy to clipboard")
    print("   • Mobile-responsive design")
    print("\n⚠️  Press Ctrl+C to stop the server\n")
    print("="*60 + "\n")
    
    # Run with gunicorn in production, Flask dev server locally
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, host='0.0.0.0', port=port)

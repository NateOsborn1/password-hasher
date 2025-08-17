# 🔐 Password Hasher Web Application

A modern, responsive web interface for your password generator script that works across all devices - mobile, PC, and Mac.

## ✨ Features

- **Generate Passwords**: Create new passwords using your naming conventions
- **Update Versions**: Increment password versions when you need to change them
- **Regenerate Old Passwords**: Recreate previous passwords using specific versions
- **View Log**: Track all your password versions and update history
- **Responsive Design**: Works perfectly on mobile, tablet, and desktop
- **Copy to Clipboard**: One-click password copying
- **Modern UI**: Beautiful, intuitive interface with smooth animations

## 🚀 Quick Start

### 1. Install Dependencies

**Option A: Use the startup script (Recommended)**
```bash
./start.sh
```

**Option B: Use the Python startup script**
```bash
python3 start_python.py
```

**Option C: Manual setup with virtual environment**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### 2. Run the Application

The startup scripts will automatically handle everything for you!

### 3. Open Your Browser

Navigate to: `http://localhost:5001`

## 📱 Cross-Platform Access

### Local Network Access
To access from other devices on your network (mobile, other computers):

1. Find your computer's IP address:
   - **Mac/Linux**: `ifconfig` or `ip addr`
   - **Windows**: `ipconfig`

2. Access from other devices using: `http://YOUR_IP_ADDRESS:5001`

### Mobile Access
- Works perfectly on mobile browsers
- Responsive design adapts to any screen size
- Touch-friendly interface

## 🔧 How It Works

Your password generator creates deterministic passwords based on:
- **Website/Account**: The service you're logging into
- **Account Name**: Your username/email for that service
- **Salt**: Your secret phrase (keep this private!)
- **Version**: Automatically managed version number

The system generates a SHA-256 hash with "O!" prefix, ensuring:
- **Consistency**: Same inputs always produce the same password
- **Security**: Cryptographically strong hashing
- **Versioning**: Easy password updates when needed

## 📋 Usage Examples

### Generate a New Password
1. Go to "Generate Password" tab
2. Enter website (e.g., "gmail.com")
3. Enter your account name (e.g., "john.doe")
4. Enter your salt (e.g., "mySecretPhrase123")
5. Click "Generate Password"
6. Copy the generated password

### Update Password Version
1. Go to "Update Version" tab
2. Enter the website name
3. Click "Update Version"
4. The version number increments automatically

### Regenerate Old Password
1. Go to "Regenerate Old" tab
2. Enter all the original details including the version number
3. Click "Regenerate Password"
4. Get the exact same password you had before

## 🛡️ Security Features

- **Deterministic**: Same inputs always produce the same output
- **No Storage**: Passwords are generated on-demand, not stored
- **Version Control**: Track password changes without losing old ones
- **Salt Protection**: Your secret salt adds extra security layer

## 🌐 Deployment Options

### Local Development
- Perfect for personal use
- Access from any device on your network
- No internet required

### Cloud Deployment
- Deploy to services like Heroku, Railway, or DigitalOcean
- Access from anywhere with internet
- Share with trusted family members

### Docker Deployment
```bash
docker build -t password-hasher .
docker run -p 5000:5000 password-hasher
```

## 📁 Project Structure

```
PasswordHasher/
├── app.py              # Flask web application
├── main.py             # Original command-line script
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Web interface
├── log.txt            # Password version log (auto-created)
└── README.md          # This file
```

## 🔄 API Endpoints

- `GET /` - Main web interface
- `POST /generate` - Generate new password
- `POST /update-version` - Update password version
- `POST /regenerate` - Regenerate old password
- `GET /log` - Get password version log

## 🎨 Customization

The web interface is fully customizable:
- Modify colors and styling in the CSS section
- Add new features by extending the JavaScript
- Customize the Flask backend for additional functionality

## 🚨 Important Notes

- **Keep your salt secret** - it's the key to your password security
- **Backup your log.txt** - it contains your version history
- **Use HTTPS in production** - especially if deploying publicly
- **Regular updates** - keep dependencies updated for security

## 🔧 Troubleshooting

### "externally-managed-environment" Error
If you see this error on macOS, it means you're trying to install packages globally. The startup scripts automatically handle this by creating a virtual environment.

### Virtual Environment Issues
- **Delete and recreate**: `rm -rf venv` then run the startup script again
- **Activate manually**: `source venv/bin/activate` (macOS/Linux) or `venv\Scripts\activate` (Windows)
- **Check Python version**: Ensure you have Python 3.7+ installed

### Port Already in Use
If port 5001 is busy, you can modify `app.py` to use a different port:
```python
app.run(debug=True, host='0.0.0.0', port=5002)  # Change 5002 to any available port
```

## 🤝 Contributing

Feel free to enhance this application:
- Add new password generation algorithms
- Improve the UI/UX
- Add additional security features
- Create mobile apps using the API

## 📄 License

This project is open source. Use it responsibly and keep your passwords secure!

---

**Happy Password Hashing! 🔐✨**

from flask import Flask, render_template, request, jsonify
import hashlib
import json
from datetime import datetime
import os

app = Flask(__name__)

# File to store log data (Account, version, date created)
LOG_FILE = "log.txt"

# Load existing log data from the file
def load_log():
    try:
        with open(LOG_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

# Save updated log data to the file
def save_log(log_data):
    with open(LOG_FILE, "w") as file:
        json.dump(log_data, file, indent=4)

# Generate a hashed password with version number included
def generate_hashed_password(account, password, salt, version):
    data = f"{account}{password}{salt}{version}"
    return "O!" + hashlib.sha256(data.encode()).hexdigest()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_password():
    data = request.get_json()
    account = data.get('account', '').strip()
    password = data.get('password', '').strip()
    salt = data.get('salt', '').strip()
    
    if not all([account, password, salt]):
        return jsonify({'error': 'All fields are required'}), 400
    
    log_data = load_log()
    version = log_data.get(account, {}).get("version", 1)
    hashed_password = generate_hashed_password(account, password, salt, version)
    
    return jsonify({
        'hashed_password': hashed_password,
        'version': version,
        'account': account
    })

@app.route('/update-version', methods=['POST'])
def update_version():
    data = request.get_json()
    account = data.get('account', '').strip()
    
    if not account:
        return jsonify({'error': 'Account name is required'}), 400
    
    log_data = load_log()
    if account not in log_data:
        log_data[account] = {"version": 1, "updated_at": str(datetime.now())}
    else:
        log_data[account]["version"] += 1
        log_data[account]["updated_at"] = str(datetime.now())
    
    save_log(log_data)
    
    return jsonify({
        'message': f'Account "{account}" updated to version {log_data[account]["version"]}',
        'version': log_data[account]["version"]
    })

@app.route('/regenerate', methods=['POST'])
def regenerate_password():
    data = request.get_json()
    account = data.get('account', '').strip()
    password = data.get('password', '').strip()
    salt = data.get('salt', '').strip()
    version = data.get('version', '').strip()
    
    if not all([account, password, salt, version]):
        return jsonify({'error': 'All fields are required'}), 400
    
    try:
        version = int(version)
    except ValueError:
        return jsonify({'error': 'Version must be a number'}), 400
    
    hashed_password = generate_hashed_password(account, password, salt, version)
    
    return jsonify({
        'hashed_password': hashed_password,
        'version': version,
        'account': account
    })

@app.route('/log')
def get_log():
    log_data = load_log()
    return jsonify(log_data)

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    
    # Get port from environment variable (for Railway) or use default
    port = int(os.environ.get('PORT', 5001))
    
    # Only run in debug mode if not in production
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    app.run(debug=debug, host='0.0.0.0', port=port)

# Complete Setup Guide - Student RFID Scanner System

## Prerequisites Checklist

- [ ] Python 3.8 or higher installed
- [ ] Arduino IDE installed
- [ ] Git installed
- [ ] Twilio account (for SMS)
- [ ] Hardware assembled (see Hardware Requirements)
- [ ] USB cables for Arduino boards

## Step-by-Step Installation

### Phase 1: Repository Setup

#### 1.1 Clone Repository

```bash
cd C:\Projects  # or your preferred location
git clone https://github.com/johnpauljebulan5-code/student-rfid-scanner.git
cd student-rfid-scanner
```

#### 1.2 Create Python Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 1.3 Install Dependencies

```bash
pip install -r flask_api/requirements.txt
```

### Phase 2: Arduino Setup

#### 2.1 Install Arduino Libraries

1. Open Arduino IDE
2. Go to **Sketch** → **Include Library** → **Manage Libraries**
3. Install the following:
   - `MFRC522` by GithubCommunity
   - `LiquidCrystal_I2C` by Frank de Brabander

#### 2.2 Upload RFID Scanner Firmware

1. Connect Arduino to computer
2. Open `arduino_code/rfid_scanner.ino` in Arduino IDE
3. Select correct **Board** and **Port**
4. Click **Upload**
5. Note the COM port (e.g., COM3)

#### 2.3 Upload LCD Display Firmware

1. Connect second Arduino (if using separate boards)
2. Open `arduino_code/lcd_display.ino`
3. Select correct **Board** and **Port**
4. Click **Upload**
5. Note the COM port (e.g., COM4)

### Phase 3: Configuration

#### 3.1 Identify Serial Ports

```python
# Find_ports.py - Run this to find your ports
import serial.tools.list_ports

ports = serial.tools.list_ports.comports()
for port in ports:
    print(f"Port: {port.device}")
    print(f"Description: {port.description}")
    print(f"Serial Number: {port.serial_number}")
    print("---")
```

#### 3.2 Setup Environment Variables

```bash
# Copy example file
cp .env.example .env

# Edit .env with your settings
```

**Windows:**
```
notepad .env
```

**macOS/Linux:**
```
nano .env
```

#### 3.3 Add Twilio Credentials

Get from https://www.twilio.com/console:

1. Log in to Twilio Console
2. Copy **Account SID**
3. Copy **Auth Token**
4. Copy your **Phone Number** (in format: +1XXXXXXXXXX)

Update `.env`:
```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
RFID_SCANNER_PORT=COM3
LCD_DISPLAY_PORT=COM4
```

### Phase 4: Initial Student Data

#### 4.1 Create Sample Students

Create `create_students.py`:

```python
from scanner.student_manager import StudentManager, Student

# Initialize manager
manager = StudentManager()

# Add sample students
students_data = [
    {
        "rfid_number": "SCH-2026-001001",
        "id_number": "STU001",
        "first_name": "John",
        "last_name": "Doe",
        "middle_initial": "P",
        "guardian_emergency_number": "+1-555-0101"
    },
    {
        "rfid_number": "SCH-2026-001002",
        "id_number": "STU002",
        "first_name": "Jane",
        "last_name": "Smith",
        "middle_initial": "M",
        "guardian_emergency_number": "+1-555-0102"
    },
    {
        "rfid_number": "SCH-2026-001003",
        "id_number": "STU003",
        "first_name": "Michael",
        "last_name": "Johnson",
        "middle_initial": "A",
        "guardian_emergency_number": "+1-555-0103"
    }
]

# Add all students
for student_data in students_data:
    student = Student(**student_data)
    manager.add_student(student)

# Save to file
manager.save_to_json("students.json")
print(f"✓ Created {len(students_data)} sample students")
```

Run it:
```bash
python create_students.py
```

### Phase 5: Testing

#### 5.1 Test Serial Connections

Create `test_serial.py`:

```python
import serial
import time

def test_port(port, baudrate=9600):
    try:
        ser = serial.Serial(port, baudrate, timeout=1)
        time.sleep(2)
        print(f"✓ Successfully connected to {port}")
        ser.close()
        return True
    except Exception as e:
        print(f"✗ Failed to connect to {port}: {e}")
        return False

# Test RFID scanner port
test_port("COM3")

# Test LCD display port
test_port("COM4")
```

#### 5.2 Test Flask API

```bash
# Start Flask in test mode
python flask_api/app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

Test endpoints:
```bash
# In another terminal
curl http://localhost:5000/api/health
curl http://localhost:5000/api/students
```

#### 5.3 Test Web Dashboard

1. Open `web_frontend/index.html` in browser
2. Try adding a test student
3. Try searching for a student
4. Check system statistics

### Phase 6: Running the System

#### 6.1 Start Flask API

```bash
cd flask_api
python app.py
```

Expected output:
```
* Serving Flask app 'app'
* Running on http://0.0.0.0:5000
```

#### 6.2 Start RFID Scanner (New Terminal)

```bash
# Activate virtual environment first (if not already)
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

python scanner/rfid_scanner_enhanced.py
```

Expected output:
```
✓ RFID Scanner connected on COM3
✓ LCD Display connected on COM4
✓ Loaded 3 students
==================================================
🚀 RFID Scanner Started
📱 Ready to scan ID cards...
==================================================
```

#### 6.3 Access Web Dashboard

Open browser to: `file:///path/to/student-rfid-scanner/web_frontend/index.html`

Or run a local web server:
```bash
# Python 3
python -m http.server 8000 --directory web_frontend

# Then open: http://localhost:8000
```

## Wiring Diagram

### RFID Reader (MFRC522)

```
MFRC522 → Arduino
SDA     → Pin 10 (SS)
SCK     → Pin 13 (SCK)
MOSI    → Pin 11 (MOSI)
MISO    → Pin 12 (MISO)
GND     → GND
3.3V    → 3.3V
RST     → Pin 9 (RST_PIN)
```

### LCD Display (I2C)

```
LCD I2C → Arduino
GND  → GND
VCC  → 5V
SDA  → SDA (A4)
SCL  → SCL (A5)
```

## Troubleshooting

### Issue: "Module 'serial' not found"
**Solution:**
```bash
pip install pyserial
```

### Issue: "COM Port in use"
**Solution:**
- Close Arduino IDE
- Restart the scanner script
- Check if another process is using the port

### Issue: "Twilio credentials error"
**Solution:**
- Verify credentials in `.env`
- Check for extra spaces
- Re-copy from Twilio Console

### Issue: LCD not displaying
**Solution:**
```cpp
// Run this sketch to find I2C address
#include <Wire.h>

void setup() {
  Serial.begin(9600);
  Wire.begin();
  Serial.println("I2C Scanner");
}

void loop() {
  for (int i = 0; i < 127; i++) {
    Wire.beginTransmission(i);
    int error = Wire.endTransmission();
    if (error == 0) {
      Serial.print("I2C device at address: 0x");
      Serial.println(i, HEX);
    }
  }
  delay(5000);
}
```

### Issue: "Port not found" errors
**Solution:**
```bash
# List all ports
python -c "import serial.tools.list_ports; print([p.device for p in serial.tools.list_ports.comports()])"
```

## Performance Optimization

### For Production

1. **Switch to SQLite Database**
```bash
pip install flask-sqlalchemy
```

2. **Use Gunicorn instead of Flask dev server**
```bash
pip install gunicorn
gunicorn flask_api/app.py
```

3. **Enable HTTPS**
- Get SSL certificate (Let's Encrypt)
- Configure Flask for HTTPS

4. **Add Authentication**
- Implement user login for dashboard
- Use API tokens

## Backup & Recovery

### Backup Student Data

```bash
# Create backup
cp students.json students.json.backup

# Create timestamped backup
cp students.json students.json.$(date +%Y%m%d_%H%M%S).backup
```

### Restore from Backup

```bash
cp students.json.backup students.json
```

## Maintenance

### Weekly
- Check scan logs for errors
- Verify SMS notifications are working
- Test RFID reader with sample cards

### Monthly
- Backup student database
- Review and update student emergency contacts
- Check Arduino connections for loose wires

### Quarterly
- Update Python packages
- Review security settings
- Audit access logs

## Support

- **Documentation**: See `README.md`
- **Issues**: Create GitHub issue
- **Email**: your-email@example.com

---

Last Updated: April 12, 2026
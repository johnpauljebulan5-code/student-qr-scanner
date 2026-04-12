import serial
import time
from datetime import datetime
from scanner.student_manager import StudentManager, Student
from sms_notifications.sms_notifier import SMSNotifier
import threading
import random

class RFIDScannerWithDisplay:
    """RFID Scanner with LCD display, greetings, and SMS notifications"""
   
    def __init__(self, port: str = "COM3", baudrate: int = 9600,
                 lcd_port: str = "COM4", twilio_sid: str = "",
                 twilio_token: str = "", twilio_phone: str = ""):
        """
        Initialize RFID scanner with display
        port: Serial port for RFID scanner
        lcd_port: Serial port for LCD display
        twilio_sid, twilio_token: Twilio SMS credentials
        """
        self.port = port
        self.baudrate = baudrate
        self.serial = None
        self.lcd_port = lcd_port
        self.lcd_serial = None
        self.student_manager = StudentManager()
       
        # SMS Notifier
        self.sms_notifier = SMSNotifier(twilio_sid, twilio_token, twilio_phone) if twilio_sid else None
       
        # Greeting messages
        self.greetings = [
            "Welcome, {name}!",
            "Hello, {name}! Have a great day!",
            "Good to see you, {name}!",
            "Welcome back, {name}!",
            "Great to have you here, {name}!"
        ]
   
    def connect_scanner(self) -> bool:
        """Connect to RFID scanner"""
        try:
            self.serial = serial.Serial(self.port, self.baudrate, timeout=1)
            time.sleep(2)
            print(f"✓ RFID Scanner connected on {self.port}")
            return True
        except Exception as e:
            print(f"✗ Error connecting to scanner: {e}")
            return False
   
    def connect_display(self) -> bool:
        """Connect to LCD display"""
        try:
            self.lcd_serial = serial.Serial(self.lcd_port, self.baudrate, timeout=1)
            time.sleep(2)
            print(f"✓ LCD Display connected on {self.lcd_port}")
            return True
        except Exception as e:
            print(f"⚠️  Warning: LCD Display not connected on {self.lcd_port}")
            return False
   
    def send_to_display(self, line1: str, line2: str = "", line3: str = "", line4: str = ""):
        """Send message to LCD display (16x4 or 16x2 display)"""
        if not self.lcd_serial:
            return False
       
        try:
            # Clear display
            self.lcd_serial.write(b'\x01')  # LCD clear command
            time.sleep(0.5)
           
            # Send text (limit to 16 characters per line)
            message = f"{line1[:16]}\n{line2[:16]}\n{line3[:16]}\n{line4[:16]}"
            self.lcd_serial.write(message.encode('utf-8'))
           
            return True
        except Exception as e:
            print(f"⚠️  Error sending to display: {e}")
            return False
   
    def display_greeting(self, student: Student, scan_time: datetime):
        """Display greeting and student info on LCD"""
        full_name = f"{student.first_name} {student.middle_initial} {student.last_name}"
        time_str = scan_time.strftime("%H:%M:%S")
       
        # Line 1: Greeting
        greeting = f"Welcome, {student.first_name}!"
       
        # Line 2: Full name
        line2 = full_name[:16]
       
        # Line 3: Time
        line3 = f"Time: {time_str}"
       
        # Line 4: Status
        line4 = "Have a great day!"
       
        self.send_to_display(greeting, line2, line3, line4)
        print(f"\n✓ Display Updated:")
        print(f"  {greeting}")
        print(f"  {line2}")
        print(f"  {line3}")
        print(f"  {line4}")
   
    def display_error(self):
        """Display error message on LCD"""
        self.send_to_display("ERROR!", "ID Not Found", "Please try again", "")
        print("✗ Error displayed on screen")
   
    def send_sms_notification(self, student: Student, scan_time: datetime):
        """Send SMS to guardian"""
        if not self.sms_notifier or not self.sms_notifier.enabled:
            print("⚠️  SMS notifications disabled")
            return False
       
        full_name = f"{student.first_name} {student.middle_initial} {student.last_name}"
        time_str = scan_time.strftime("%I:%M %p")  # 12-hour format
        date_str = scan_time.strftime("%B %d, %Y")
       
        message = f"""Hello! Your child {full_name} scanned their ID at school.
       
Date: {date_str}
Time: {time_str}
ID: {student.id_number}

If this wasn't expected, please contact the school immediately."""
       
        success = self.sms_notifier.send_sms(
            student.guardian_emergency_number,
            message
        )
       
        return success
   
    def read_rfid(self) -> str:
        """Read RFID from scanner"""
        if not self.serial:
            return None
       
        try:
            if self.serial.in_waiting:
                rfid_data = self.serial.readline().decode('utf-8').strip()
                return rfid_data
        except Exception as e:
            print(f"✗ Error reading RFID: {e}")
       
        return None
   
    def process_scan(self, rfid: str):
        """Process scanned RFID with display and SMS"""
        student = self.student_manager.get_student_by_rfid(rfid)
        scan_time = datetime.now()
       
        if student:
            print(f"\n{'='*50}")
            print(f"[SCAN DETECTED] {scan_time.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'='*50}")
            print(f"RFID: {rfid}")
            print(f"ID Number: {student.id_number}")
            print(f"Name: {student.first_name} {student.middle_initial} {student.last_name}")
            print(f"Guardian: {student.guardian_emergency_number}")
           
            # Display greeting on LCD
            self.display_greeting(student, scan_time)
           
            # Send SMS notification (in separate thread to not block scanning)
            if self.sms_notifier and self.sms_notifier.enabled:
                sms_thread = threading.Thread(
                    target=self.send_sms_notification,
                    args=(student, scan_time)
                )
                sms_thread.daemon = True
                sms_thread.start()
           
            # Log scan event
            self.log_scan_event(student, scan_time)
        else:
            print(f"\n✗ RFID NOT FOUND: {rfid}")
            self.display_error()
   
    def log_scan_event(self, student: Student, scan_time: datetime):
        """Log scan event to file"""
        log_entry = f"{scan_time.strftime('%Y-%m-%d %H:%M:%S')} | {student.id_number} | {student.first_name} {student.middle_initial} {student.last_name}\n"
       
        try:
            with open("logs/scan_logs.txt", "a") as f:
                f.write(log_entry)
        except Exception as e:
            print(f"⚠️  Error logging scan: {e}")
   
    def start_scanning(self):
        """Start continuous scanning loop"""
        if not self.connect_scanner():
            return
       
        if not self.connect_display():
            print("⚠️  Continuing without LCD display")
       
        # Load student data
        try:
            self.student_manager.load_from_json("students.json")
            print(f"✓ Loaded {len(self.student_manager.get_all_students())} students")
        except Exception as e:
            print(f"⚠️  Error loading students: {e}")
       
        print("\n" + "="*50)
        print("🚀 RFID Scanner Started")
        print("📱 Ready to scan ID cards...")
        print("="*50 + "\n")
       
        try:
            while True:
                rfid = self.read_rfid()
               
                if rfid:
                    self.process_scan(rfid)
                    time.sleep(2)  # Prevent multiple reads of same card
               
                time.sleep(0.1)
       
        except KeyboardInterrupt:
            print("\n✓ Scanning stopped.")
            self.disconnect()
   
    def disconnect(self):
        """Disconnect from scanner and display"""
        if self.serial:
            self.serial.close()
        if self.lcd_serial:
            self.lcd_serial.close()
        print("✓ Disconnected")
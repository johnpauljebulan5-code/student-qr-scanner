from twilio.rest import Client
from datetime import datetime

class SMSNotifier:
    """Send SMS notifications to guardians using Twilio"""
   
    def __init__(self, account_sid: str, auth_token: str, from_phone: str):
        """
        Initialize Twilio SMS service
        account_sid: Twilio Account SID
        auth_token: Twilio Auth Token
        from_phone: Your Twilio phone number (e.g., "+1234567890")
        """
        try:
            self.client = Client(account_sid, auth_token)
            self.from_phone = from_phone
            self.enabled = True
        except Exception as e:
            print(f"⚠️  Warning: Could not initialize Twilio: {e}")
            self.enabled = False
   
    def send_sms(self, to_phone: str, message: str) -> bool:
        """Send SMS message to guardian"""
        if not self.enabled:
            print("⚠️  SMS service is disabled")
            return False
       
        try:
            message_obj = self.client.messages.create(
                body=message,
                from_=self.from_phone,
                to=to_phone
            )
           
            print(f"✓ SMS sent successfully (SID: {message_obj.sid})")
            return True
       
        except Exception as e:
            print(f"✗ Failed to send SMS: {e}")
            return False
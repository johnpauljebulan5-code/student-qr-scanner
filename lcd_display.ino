#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Initialize 16x4 LCD on address 0x27
LiquidCrystal_I2C lcd(0x27, 16, 4);

void setup() {
  Serial.begin(9600);
 
  // Initialize LCD
  lcd.init();
  lcd.backlight();
 
  // Display startup message
  lcd.setCursor(0, 0);
  lcd.print("RFID Scanner");
  lcd.setCursor(0, 1);
  lcd.print("System Ready");
 
  delay(2000);
  lcd.clear();
}

void loop() {
  // Read data from Python/Serial
  if (Serial.available() > 0) {
    String line = Serial.readStringUntil('\n');
    displayMessage(line);
  }
 
  delay(100);
}

void displayMessage(String message) {
  // Split message by newlines and display
  lcd.clear();
 
  int line = 0;
  int startPos = 0;
 
  for (int i = 0; i <= message.length() && line < 4; i++) {
    if (message[i] == '\n' || i == message.length()) {
      String lineText = message.substring(startPos, i);
     
      // Limit to 16 characters
      if (lineText.length() > 16) {
        lineText = lineText.substring(0, 16);
      }
     
      lcd.setCursor(0, line);
      lcd.print(lineText);
     
      line++;
      startPos = i + 1;
    }
  }
}
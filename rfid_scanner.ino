#include <SPI.h>
#include <MFRC522.h>

// Define pins
#define RST_PIN 9
#define SS_PIN 10

// Create MFRC522 instance
MFRC522 mfrc522(SS_PIN, RST_PIN);

void setup() {
  Serial.begin(9600);
  SPI.begin();
  mfrc522.PCD_Init();
 
  Serial.println("RFID Scanner Ready");
  delay(1000);
}

void loop() {
  // Look for new cards
  if (!mfrc522.PICC_IsNewCardPresent()) {
    return;
  }
 
  // Select one of the cards
  if (!mfrc522.PICC_ReadCardSerial()) {
    return;
  }
 
  // Read and send UID
  String rfidData = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    rfidData += String(mfrc522.uid.uidByte[i] < 0x10 ? "0" : "");
    rfidData += String(mfrc522.uid.uidByte[i], HEX);
  }
 
  // Convert to uppercase
  rfidData.toUpperCase();
  Serial.println(rfidData);
 
  // Halt PICC
  mfrc522.PICC_HaltA();
  mfrc522.PCD_StopCrypto1();
 
  delay(1000);
}
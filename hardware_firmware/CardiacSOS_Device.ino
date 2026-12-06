/*
 * CardiacGuard Embedded Firmware - Autonomous Cardiac & Fall Emergency Alert System
 * Hardware: ESP32 DevKit V1
 * Sensors: AD8232 (ECG), MPU6050 (IMU), NEO-6M (GPS), SIM800L / SIM7080 (GSM/LTE)
 */

#include <Wire.h>
#include <HardwareSerial.h>
#include <TinyGPS++.h>

// ---------------- HARDWARE SERIAL PINOUT ----------------
#define GPS_RX_PIN 16
#define GPS_TX_PIN 17
#define GSM_RX_PIN 25
#define GSM_TX_PIN 26

#define ECG_ANALOG_PIN 34
#define ECG_LO_MINUS_PIN 32
#define ECG_LO_PLUS_PIN 33

#define BUZZER_PIN 18
#define CANCEL_BUTTON_PIN 19

// ---------------- PATIENT MEDICAL PROFILE ----------------
const char PATIENT_NAME[] = "Alex Mercer";
const char PATIENT_BLOOD_TYPE[] = "O-Positive";
const char PATIENT_CARDIAC_HISTORY[] = "Prior Stented LAD, CAD";
const char PATIENT_ALLERGIES[] = "Penicillin";
const char EMERGENCY_PHONE_NUMBER[] = "+15551234567"; // Caregiver / Ambulance

// ---------------- OBJECTS & GLOBALS ----------------
HardwareSerial SerialGPS(1);
HardwareSerial SerialGSM(2);
TinyGPSPlus gps;

const int MPU6050_ADDR = 0x68;
float ax = 0, ay = 0, az = 0;
bool emergencyTriggered = false;

void setup() {
  Serial.begin(115200);
  SerialGPS.begin(9600, SERIAL_8N1, GPS_RX_PIN, GPS_TX_PIN);
  SerialGSM.begin(9600, SERIAL_8N1, GSM_RX_PIN, GSM_TX_PIN);

  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(CANCEL_BUTTON_PIN, INPUT_PULLUP);
  pinMode(ECG_LO_MINUS_PIN, INPUT);
  pinMode(ECG_LO_PLUS_PIN, INPUT);

  Wire.begin(21, 22);
  initMPU6050();
  initGSM();

  Serial.println("[CardiacGuard] System Initialized. Monitoring Active.");
}

void loop() {
  // Feed GPS parser
  while (SerialGPS.available() > 0) {
    gps.encode(SerialGPS.read());
  }

  // 1. Monitor Motion & Fall Impact
  checkMotionAnomaly();

  // 2. Monitor Heart ECG Waveform
  checkECGAnomaly();

  delay(50);
}

void initMPU6050() {
  Wire.beginTransmission(MPU6050_ADDR);
  Wire.write(0x6B); // Power Management 1 register
  Wire.write(0x00); // Wake up MPU6050
  Wire.endTransmission(true);
}

void initGSM() {
  delay(1000);
  SerialGSM.println("AT");
  delay(500);
  SerialGSM.println("AT+CMGF=1"); // Set SMS text mode
  delay(500);
}

void checkMotionAnomaly() {
  Wire.beginTransmission(MPU6050_ADDR);
  Wire.write(0x3B);
  Wire.endTransmission(false);
  Wire.requestFrom(MPU6050_ADDR, 6, true);

  int16_t rawX = (Wire.read() << 8) | Wire.read();
  int16_t rawY = (Wire.read() << 8) | Wire.read();
  int16_t rawZ = (Wire.read() << 8) | Wire.read();

  ax = rawX / 16384.0;
  ay = rawY / 16384.0;
  az = rawZ / 16384.0;

  float totalG = sqrt(ax * ax + ay * ay + az * az);

  // Fall or extreme shake threshold (> 2.8g)
  if (totalG > 2.8 && !emergencyTriggered) {
    Serial.println("[ALERT] High-G Impact / Violent Motion Detected!");
    delay(1000);
    // Verify post-impact immobility or trigger countdown
    initiateEmergencySequence("FALL / SEVERE DISTRESS DETECTED");
  }
}

void checkECGAnomaly() {
  // Check if ECG electrodes are detached
  if (digitalRead(ECG_LO_MINUS_PIN) == 1 || digitalRead(ECG_LO_PLUS_PIN) == 1) {
    return; // Lead off, ignore reading
  }

  int ecgValue = analogRead(ECG_ANALOG_PIN);
  
  // Asystole / Flatline detection (continuous low/zero amplitude for > 4s)
  // Or Extreme Tachycardia (constant saturated peaks)
  // Simplified analog threshold trigger:
  if ((ecgValue < 100 || ecgValue > 3900) && !emergencyTriggered) {
    static unsigned long anomalyStartTime = 0;
    if (anomalyStartTime == 0) anomalyStartTime = millis();

    if (millis() - anomalyStartTime > 4000) {
      Serial.println("[ALERT] Critical ECG Anomaly (Arrhythmia/Asystole)!");
      initiateEmergencySequence("CRITICAL CARDIAC EVENT / ARRHYTHMIA");
      anomalyStartTime = 0;
    }
  }
}

void initiateEmergencySequence(const char* reason) {
  Serial.println("[PRE-ALARM] 10-Second Abort Countdown Started...");
  unsigned long countdownStart = millis();
  bool aborted = false;

  // 10-Second Audible Warning Window
  while (millis() - countdownStart < 10000) {
    digitalWrite(BUZZER_PIN, HIGH);
    delay(200);
    digitalWrite(BUZZER_PIN, LOW);
    delay(200);

    // If patient presses physical cancel button
    if (digitalRead(CANCEL_BUTTON_PIN) == LOW) {
      Serial.println("[ABORTED] Emergency cancelled by user.");
      aborted = true;
      break;
    }
  }

  if (!aborted) {
    emergencyTriggered = true;
    dispatchCellularEmergency(reason);
  }
}

void dispatchCellularEmergency(const char* reason) {
  Serial.println("[DISPATCH] Sending Emergency SMS and Initiating Call...");

  String mapsUrl = "https://maps.google.com/?q=";
  if (gps.location.isValid()) {
    mapsUrl += String(gps.location.lat(), 6) + "," + String(gps.location.lng(), 6);
  } else {
    mapsUrl += "Coordinates_Acquiring_LastKnownCellTower";
  }

  // Construct Emergency Payload Message
  String message = "EMERGENCY ALERT: " + String(reason) + "\n";
  message += "Patient: " + String(PATIENT_NAME) + "\n";
  message += "Blood Type: " + String(PATIENT_BLOOD_TYPE) + "\n";
  message += "Cardiac Hist: " + String(PATIENT_CARDIAC_HISTORY) + "\n";
  message += "Allergies: " + String(PATIENT_ALLERGIES) + "\n";
  message += "Location: " + mapsUrl;

  // Send SMS via AT Commands
  SerialGSM.print("AT+CMGS=\"");
  SerialGSM.print(EMERGENCY_PHONE_NUMBER);
  SerialGSM.println("\"");
  delay(1000);
  SerialGSM.print(message);
  delay(500);
  SerialGSM.write(26); // Ctrl+Z to send
  delay(5000);

  // Trigger Direct Cellular Voice Call
  SerialGSM.print("ATD");
  SerialGSM.print(EMERGENCY_PHONE_NUMBER);
  SerialGSM.println(";");

  // Keep buzzer sounding for bystanders
  for (int i = 0; i < 20; i++) {
    digitalWrite(BUZZER_PIN, HIGH);
    delay(500);
    digitalWrite(BUZZER_PIN, LOW);
    delay(500);
  }
}

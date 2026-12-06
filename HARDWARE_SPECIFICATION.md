# Dedicated Cardiac IoT Emergency Wearable (CardiacGuard Device)
## Hardware Engineering Specification & Bill of Materials (BOM)

### 1. Device Concept: Cellular Chest-Patch or Biometric Wristband
Unlike a smartphone app, a dedicated medical IoT device operates autonomously without user action, monitors direct cardiac biopotentials (ECG/PPG), detects unconscious falls, and transmits GPS coordinates directly over cellular networks (LTE-M/NB-IoT).

---

### 2. Hardware Architecture & Component Selection

```
┌─────────────────────────────────────────────────────────────┐
│                    CENTRAL MICROCONTROLLER                  │
│               Nordic nRF9160 or ESP32-S3 + Cellular         │
└──────┬──────────────────────┬──────────────────────┬────────┘
       │                      │                      │
       ▼                      ▼                      ▼
[ BIOMEDICAL SENSORS ]  [ MOTION & FALL ]     [ TELEMETRY & GPS ]
• MAX30003 (ECG AFE)    • LSM6DSOX 6-Axis IMU • Quectel BG95 / SIM7080G
  - Direct R-R peak       - Impact detection    (LTE-M / NB-IoT / 2G)
  - V-Fib & Asystole      - Post-fall zero-   • Integrated GNSS / GPS
• MAX30102 (PPG)          movement monitor      (Multi-constellation)
  - Blood pulse & SpO2
       │                      │                      │
       └──────────────────────┼──────────────────────┘
                              ▼
                     [ HUMAN INTERFACE ]
                     • Tactile SOS Squeeze Button (Recessed)
                     • 85dB Piezo Buzzer + ERM Vibration Motor
                     • Cancel / Disarm Button (10-second window)
```

---

### 3. Complete Bill of Materials (BOM)

| Component | Part Number | Purpose | Approximate Cost |
| :--- | :--- | :--- | :--- |
| **Main SoC & Cellular** | **Nordic nRF9160 SiP** (or **ESP32-S3 + SIM7080G**) | Low-power ARM Cortex-M33, built-in LTE-M/NB-IoT modem, and GNSS | \$25 – \$35 |
| **ECG Analog Front-End** | **Analog Devices MAX30003** | Clinical-grade single-channel ECG biopotential AFE for detecting Asystole, V-Fib, and R-R intervals | \$5.50 |
| **Optical Pulse Sensor** | **Maxim MAX30102** | Photoplethysmography (PPG) pulse rate and peripheral oxygen saturation ($SpO_2$) | \$3.00 |
| **Inertial Measurement Unit** | **STMicroelectronics LSM6DSOX** | Ultra-low power 6-axis IMU with embedded Machine Learning Core for fall/impact detection | \$2.20 |
| **Haptic & Acoustic** | **Piezo Buzzer + 3V ERM Motor** | 10-second pre-alarm countdown before emergency dispatch to cancel false triggers | \$1.20 |
| **Power Management** | **TI BQ25120A** + 3.7V 650mAh LiPo | Ultra-low $I_q$ battery charger and buck regulator (lasts 3–5 days per charge) | \$4.00 |
| **Enclosure** | IP67 Water-Resistant Casing | Medical-grade silicone wrist strap or hypoallergenic adhesive chest patch | \$4.00 |

---

### 4. Autonomous Trigger Logic (No User Action Required)

The device triggers the emergency pipeline under three conditions:

#### Condition A: Biometric Cardiac Collapse (Autonomous)
- **Ventricular Fibrillation (V-Fib) / Tachycardia:** ECG detects chaotic rhythm or sustained heart rate $> 190 \text{ BPM}$ for $\ge 5 \text{ seconds}$.
- **Asystole (Flatline):** ECG detects zero R-peaks + PPG detects loss of pulsatile blood flow for $\ge 4 \text{ seconds}$.

#### Condition B: Impact + Immobility Fall Detection (Autonomous)
1. **Impact Phase:** IMU measures acceleration spike $> 3.2g$.
2. **Reorientation Phase:** Significant orientation change detected (body going horizontal).
3. **Immobility Phase:** Device registers near-zero motion for $\ge 10 \text{ seconds}$ following the impact.

#### Condition C: Manual Tactile Panic Trigger (Manual Override)
- A physical, recessed mechanical button held down for $1.5 \text{ seconds}$ during conscious chest pain/angina.

---

### 5. False Alarm Suppression Sequence

```
[ TRIGGER CRITERIA MET (Biometric / Fall / Button) ]
                        │
                        ▼
      [ 10-SECOND LOCAL WARNING PERIOD ]
      • High-intensity vibration motor pulses
      • Intermittent 85dB acoustic chirp
      • LED indicator turns flashing amber
                        │
         ┌──────────────┴──────────────┐
         ▼                             ▼
   [ User presses ]              [ 10 Seconds Expire ]
   [ CANCEL button ]             [ No Input Received ]
         │                             │
         ▼                             ▼
    [ ABORT ]               [ CRITICAL DISPATCH ]
   (No transmission)        1. Turn on GNSS & fix coordinates
                            2. Transmit GSM SMS to Emergency Contacts
                            3. Send MQTT / HTTP JSON payload to cloud
                            4. Activate loud emergency siren beacon
```

---

### 6. Emergency Data Packet Transmitted via Cellular

```json
{
  "device_id": "CG-IOT-88412",
  "trigger_source": "ASYSTOLE_DETECTED",
  "timestamp_utc": "2026-10-22T22:22:00Z",
  "coordinates": {
    "lat": 17.385044,
    "lng": 78.486671,
    "accuracy_meters": 2.8,
    "maps_url": "https://maps.google.com/?q=17.385044,78.486671"
  },
  "patient_medical_id": {
    "name": "Alex Mercer",
    "age": 62,
    "blood_group": "O-Positive",
    "critical_conditions": ["Prior STEMI", "Stented LAD"],
    "allergies": ["Penicillin"]
  },
  "vitals_at_event": {
    "heart_rate_bpm": 0,
    "r_r_interval_ms": 0,
    "spo2_percent": 68,
    "post_impact_immobility_seconds": 12
  }
}
```

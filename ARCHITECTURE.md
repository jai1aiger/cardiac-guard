# CardiacGuard: Shake-Triggered Emergency SOS System
## System Architecture & Technical Specification

### 1. Overview
CardiacGuard is an emergency-response mobile application engineered for individuals at risk of acute cardiac events (myocardial infarction, sudden cardiac arrest, acute arrhythmia, angina). During cardiac distress, motor control degrades within seconds, rendering standard multi-step phone unlocking and emergency dialing unfeasible. 

The application utilizes high-g triaxial accelerometer monitoring to detect an aggressive shake pattern, initiating an automated high-priority emergency pipeline even while the device is locked.

---

### 2. Detection Algorithm & Math
To differentiate intentional aggressive distress shaking from everyday motion (walking, running, dropping the device, or riding in a vehicle), the system evaluates:

1. **Euclidean Acceleration Vector Magnitude:**
   $$\|a(t)\| = \sqrt{a_x^2 + a_y^2 + a_z^2}$$

2. **Dynamic Acceleration Delta (Gravity Subtracted):**
   $$\Delta a(t) = \left| \|a(t)\| - g \right| \quad \text{where } g \approx 9.80665 \text{ m/s}^2$$

3. **Peak Reversal Counter (Sliding Window):**
   - **Threshold:** $\Delta a(t) \ge 2.7g \approx 26.5 \text{ m/s}^2$
   - **Window Size ($T_w$):** 1,800 ms
   - **Required Directional Peaks ($N_{peaks}$):** $\ge 3$ distinct positive/negative directional zero-crossings
   - **Drop Suppression:** Single high-g spike (> 3.5g) followed by zero movement is classified as a drop and ignored.

---

### 3. State Machine & Execution Flow

```
[ IDLE / MONITORING ]
       │
       ▼ (Aggressive Shake Detected: 3 peaks > 2.7g in 1.8s)
[ TRIGGER CONFIRMATION (COUNTDOWN) ]
       │ ── 5-Second Loud Audible Countdown + Haptic Pulse
       │ ── Screen turns on over Lock Screen with large CANCEL button
       ├───────────────────────────────┐
       ▼ (User taps Cancel)            ▼ (Countdown expires / No response)
  [ ABORTED ]                  [ CRITICAL EMERGENCY DISPATCH ]
                                       │
                ┌──────────────────────┼──────────────────────┐
                ▼                      ▼                      ▼
        [ Relatives / ICE ]    [ Emergency / Ambulance ] [ Bystander CPR ]
        - Direct SMS via GSM   - 112/911 Direct Call    - Max volume siren
        - Live Google Maps Link - Nearest Hospital lookup - 110 BPM metronome
        - Patient Medical Card  - Overpass API Geocoding - Visual CPR guide
```

---

### 4. Patient Medical Profile Schema

```json
{
  "patient_id": "PT-90421",
  "name": "Alex Mercer",
  "age": 62,
  "blood_type": "O-Positive",
  "cardiac_history": [
    "Coronary Artery Disease (CAD)",
    "Drug-Eluting Stent (LAD) - 2024",
    "Ventricular Arrhythmia"
  ],
  "allergies": ["Penicillin", "Iodinated Contrast"],
  "current_medications": [
    "Aspirin 75mg daily",
    "Clopidogrel 75mg",
    "Atorvastatin 40mg",
    "Metoprolol 25mg"
  ],
  "emergency_contacts": [
    { "name": "Sarah Mercer (Spouse)", "phone": "+15551234567", "relation": "Primary" },
    { "name": "Dr. Ronald Vance (Cardiologist)", "phone": "+15559876543", "relation": "Physician" }
  ]
}
```

---

### 5. Multi-Channel Dispatch Strategy

| Channel | Target | Protocol | Fallback / Redundancy |
| :--- | :--- | :--- | :--- |
| **Direct GSM SMS** | Relatives / ICE Contacts | Android `SmsManager` multipart SMS | Works completely offline without active data connection |
| **Emergency Voice Call** | Local Emergency Dispatch (112 / 911) | Android `Intent.ACTION_CALL` | Direct cellular voice line |
| **Hospital ER Dispatch** | Nearest Trauma / Cardiology Center | Overpass OpenStreetMap API $\rightarrow$ Webhook | Auto-locates top 3 facilities within 5km radius |
| **Local Bystander CPR** | On-scene bystanders | High-decibel audio beacon + screen strobe | Audio voice: *"Cardiac emergency! Call 112 and start chest compressions!"* |

# CardiacGuard: Wristband Miniaturization & Hardware Teardown
## HDI Rigid-Flex PCB Architecture & Component Transition

### 1. Feasibility: From Hobby Modules to Wristband Form Factor
Shrinking the system from a breadboard prototype into a lightweight wristband (~40mm × 35mm × 11mm, <40g) is **100% physically achievable** by transitioning from breakout boards to a **4-layer High-Density Interconnect (HDI) Rigid-Flex PCB** with surface-mount (SMD) components and a System-in-Package (SiP).

---

### 2. Component Transition Roadmap

| Breadboard Prototype Component | Dimensions | Production Wristband SMD Equivalent | Dimensions | Volume Reduction |
| :--- | :--- | :--- | :--- | :--- |
| **ESP32 DevKit V1** (Microcontroller) | 51 × 28 × 12 mm | **Nordic nRF9160 SiP** (ARM Cortex-M33 + LTE-M + GNSS) | **10 × 16 × 1.04 mm** | **98.2%** |
| **SIM800L / SIM7080G** (Cellular Module) | 40 × 25 × 8 mm | Integrated inside Nordic nRF9160 SiP | *Integrated* | **100% (No extra board)** |
| **NEO-6M** (GPS Module + Patch Antenna) | 26 × 26 × 9 mm | Integrated GNSS receiver + **Abracon Ceramic Chip Antenna** | **3.2 × 1.6 × 1.2 mm** | **99.5%** |
| **MPU6050** (Motion Breakout) | 20 × 15 × 3 mm | **ST LSM6DSOXTR** (6-axis IMU with Machine Learning Core) | **2.5 × 3.0 × 0.83 mm** | **97.8%** |
| **AD8232 ECG** (Bulky 3-lead chest wires) | 35 × 28 × 5 mm | **Analog Devices MAX86176 / MAX30003** (Wafer-level chip) | **2.4 × 2.4 × 0.4 mm** | **99.7%** |
| **18650 Cylindrical Battery** | 65 × 18 mm (45g) | **Curved Li-Polymer Pouch Cell (3.7V 280mAh)** | **28 × 22 × 3.8 mm (6g)** | **88.0%** |
| **Large Wire Antennas** | 100mm whip wires | **LDS (Laser Direct Structuring)** antennas molded into casing | Embedded in bezel | **Zero internal volume** |

---

### 3. Wristband PCB Layer Stackup (4-Layer Rigid-Flex)

```
┌─────────────────────────────────────────────────────────────┐
│ Layer 1 (Top RF):   Antenna feeds, SiP, IMU, Micro-passives │
├─────────────────────────────────────────────────────────────┤
│ Layer 2 (Ground):   Solid Continuous RF Ground Plane (0.035)│
├─────────────────────────────────────────────────────────────┤
│ Layer 3 (Power):    Battery Rails (VBAT, 3V3, 1V8 LDO paths)│
├─────────────────────────────────────────────────────────────┤
│ Layer 4 (Bottom):   Optical PPG Sensor Window, Contact Pads │
└─────────────────────────────────────────────────────────────┘
                              │
               (Flexible Polyimide Flex Tail)
                              ▼
           [ Titanium / Stainless Wrist Electrodes ]
```

---

### 4. Critical Engineering Adaptation for the Wrist

#### The Single-Limb ECG Challenge
- **Physics Constraint:** Standard electrical ECG measures the electrical vector across the heart. Measuring ECG solely across a single wrist produces negligible voltage differential.
- **Wristband Solution:**
  1. **Primary Sensor (Continuous & Passive):** Dual-wavelength **Optical Photoplethysmography (PPG)** (Green 530nm + Infrared 880nm) on the inner wrist. Tracks arterial blood volume pulse 24/7. Detects Asystole (flatline blood flow) and lethal tachyarrhythmias without requiring user action.
  2. **Secondary Sensor (On-Demand Electrical ECG):** Base contact plate against the arm + metal outer bezel on the faceplate. When conscious, touching the bezel completes the Lead-I circuit across both arms to record a clinical single-lead ECG.

---

### 5. Power & Battery Budget in Wristband Enclosure

| Operating Mode | Subsystem State | Current Draw | Duration / Interval |
| :--- | :--- | :--- | :--- |
| **Deep Standby Monitoring** | IMU low-power mode + PPG pulse sampling @ 25Hz | **~45 µA** | 99.8% of daily cycle |
| **Active GPS Fix** | Multi-constellation GNSS receiver active | **15 mA** | Only during emergency verification |
| **LTE-M Emergency TX** | RF power amplifier transmitting @ +23 dBm | **220 mA** | 10–20 seconds during SOS burst |
| **Battery Life Target** | 280 mAh LiPo Cell | **~48 to 72 hours** continuous operation per charge |

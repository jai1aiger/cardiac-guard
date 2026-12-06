# CardiacGuard

Prototype hardware and Android SOS system built for a wrist-worn cardiac emergency alert device.

## Contents

- hardware_firmware/CardiacSOS_Device.ino: ESP32/Arduino firmware for sensor reading and SOS dispatch.
- android/app/src/main/java/com/cardiacguard/sos/ShakeDetector.kt: Android accelerometer listener that catches deliberate triple-shake distress gestures while ignoring everyday drops or walking motion.
- ARCHITECTURE.md, HARDWARE_SPECIFICATION.md, WRISTBAND_MINIATURIZATION_PLAN.md: Hardware layout, BOM considerations, and miniaturization notes.
- generate_8k_exploded_view.py: Python script used to render exploded wristband reference views.
- research/: Case study analysis of prior personal safety wearables.

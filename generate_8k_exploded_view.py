import math
import os
from PIL import Image, ImageDraw, ImageFont

# Canvas dimensions: Strict 8K Widescreen 16:9
WIDTH = 7680
HEIGHT = 4320

def create_8k_exploded_diagram(output_path):
    print("Initializing 8K canvas (7680x4320)...")
    img = Image.new("RGBA", (WIDTH, HEIGHT), (11, 14, 20, 255))
    draw = ImageDraw.Draw(img)

    # 1. Subtle Engineering Grid Background
    grid_size = 120
    for x in range(0, WIDTH, grid_size):
        draw.line([(x, 0), (x, HEIGHT)], fill=(18, 24, 36, 120), width=1)
    for y in range(0, HEIGHT, grid_size):
        draw.line([(0, y), (WIDTH, y)], fill=(18, 24, 36, 120), width=1)

    # Major grid lines every 600px
    for x in range(0, WIDTH, 600):
        draw.line([(x, 0), (x, HEIGHT)], fill=(28, 38, 56, 180), width=2)
    for y in range(0, HEIGHT, 600):
        draw.line([(0, y), (WIDTH, y)], fill=(28, 38, 56, 180), width=2)

    # Header / Title Block
    # Top banner bar
    draw.rectangle([(200, 160), (WIDTH - 200, 360)], fill=(15, 20, 32, 230), outline=(0, 200, 255, 180), width=4)
    draw.rectangle([(200, 160), (220, 360)], fill=(0, 200, 255, 255))
    
    # Try loading default fonts or use clean bitmap drawing
    try:
        font_large = ImageFont.truetype("arialbd.ttf", 68)
        font_sub = ImageFont.truetype("arial.ttf", 36)
        font_label = ImageFont.truetype("arialbd.ttf", 42)
        font_desc = ImageFont.truetype("arial.ttf", 28)
        font_spec = ImageFont.truetype("consola.ttf", 26)
    except:
        font_large = font_sub = font_label = font_desc = font_spec = ImageFont.load_default()

    draw.text((260, 195), "CARDIACGUARD IoT — EMERGENCY WEARABLE MEDICAL WRISTBAND", fill=(255, 255, 255), font=font_large)
    draw.text((260, 280), "SYSTEM TEARDOWN & EXPLODED HARDWARE ARCHITECTURE | 8K RESOLUTION (7680 × 4320) | 16:9 WIDESCREEN", fill=(0, 200, 255), font=font_sub)
    draw.text((WIDTH - 900, 240), "ISO 13485 MEDICAL DEVICE PROTOYPE", fill=(140, 160, 190), font=font_sub)

    # Central Exploded Axis
    axis_x = WIDTH // 2
    draw.line([(axis_x, 460), (axis_x, 3950)], fill=(0, 220, 255, 120), width=4)
    # Dashed effect along axis
    for y in range(460, 3950, 40):
        draw.line([(axis_x, y), (axis_x, y + 20)], fill=(0, 255, 255, 220), width=5)

    # Exploded Layers Configuration: (y_center, width, height, color, name, specs, side)
    layers = [
        {
            "name": "1. SAPPHIRE GLASS COVER & LEAD-I ECG BEZEL",
            "y": 680,
            "rx": 580, "ry": 280,
            "fill": (25, 45, 75, 190), "outline": (100, 190, 255, 255),
            "side": "left",
            "tag": "LAYER 01",
            "specs": [
                "Material: 0.8mm Synthetic Sapphire Crystal (9 Mohs Hardness)",
                "Touch ECG Bezel: 316L Surgical Stainless Steel Ring Electrode",
                "Secondary Contact: Touched by opposite finger to complete cross-chest Lead-I ECG",
                "Optical: Anti-reflective (AR) & oleophobic coating"
            ]
        },
        {
            "name": "2. WATERPROOF SEALING O-RING & BEZEL GASKET",
            "y": 1150,
            "rx": 550, "ry": 260,
            "fill": (20, 25, 35, 120), "outline": (0, 255, 180, 240),
            "side": "right",
            "tag": "LAYER 02",
            "specs": [
                "Material: Fluoroelastomer (FKM) Precision Molded Ring",
                "Ingress Protection: IP68 (50m / 5 ATM Water Resistance)",
                "Compression Ratio: 25% under 1.2 N/m torque screws",
                "Shielding: Conductive EMI gasket integration"
            ]
        },
        {
            "name": "3. CNC UNIBODY HOUSING & EMERGENCY SOS BUTTON",
            "y": 1650,
            "rx": 640, "ry": 320,
            "fill": (30, 40, 58, 220), "outline": (180, 205, 235, 255),
            "side": "left",
            "tag": "LAYER 03",
            "specs": [
                "Chassis: Aerospace-grade 6061-T6 Anodized Aluminum / Grade 5 Titanium",
                "Emergency Trigger: Recessed tactile SOS squeeze switch with double-click guard",
                "Acoustic Vents: Dual micro-perforated Gore-Tex acoustic membranes",
                "Antenna Windows: Ceramic RF pass-through slots for 800MHz LTE bands"
            ]
        },
        {
            "name": "4. 4-LAYER HIGH-DENSITY INTERCONNECT (HDI) MOTHERBOARD",
            "y": 2220,
            "rx": 520, "ry": 250,
            "fill": (15, 60, 45, 240), "outline": (240, 195, 40, 255),
            "side": "right",
            "tag": "CORE SYSTEM",
            "specs": [
                "Processor & Radio: Nordic Semi nRF9160 SiP (ARM Cortex-M33 @ 64MHz)",
                "Cellular / GNSS: Built-in LTE-M / NB-IoT modem + Integrated Multi-GNSS",
                "Motion Sensor: ST LSM6DSOX 6-Axis IMU (Hardware Fall & Impact Core)",
                "Bio-AFE: Analog Devices MAX86176 Dual-channel ECG & Optical PPG Engine",
                "Dimensions: 28mm × 24mm × 0.8mm Rigid-Flex with ENIG gold surface finish"
            ]
        },
        {
            "name": "5. ULTRA-SLIM CURVED LITHIUM-POLYMER BATTERY",
            "y": 2780,
            "rx": 460, "ry": 220,
            "fill": (45, 55, 65, 230), "outline": (0, 220, 255, 255),
            "side": "left",
            "tag": "LAYER 05",
            "specs": [
                "Chemistry: High-energy density Lithium Cobalt Oxide (LiCoO2)",
                "Capacity: 3.7V 280mAh (1.036 Wh) Curved Ergonomic Form",
                "Battery Endurance: 48-72 Hours continuous heart & motion monitoring",
                "Safety Circuit: TI BQ25120 Integrated I2C Battery Charger & Protection PCM"
            ]
        },
        {
            "name": "6. HAPTIC ENGINE & HIGH-OUTPUT PIEZO ACOUSTIC ALARM",
            "y": 3280,
            "rx": 420, "ry": 200,
            "fill": (25, 30, 45, 220), "outline": (255, 80, 80, 255),
            "side": "right",
            "tag": "LAYER 06",
            "specs": [
                "Acoustic Alarm: 85dB @ 10cm High-Frequency Resonant Piezo Siren",
                "Haptic Motor: Precision Linear Resonant Actuator (LRA) 170Hz",
                "Function: 10-Second pre-alarm vibration/chirp to abort false triggers",
                "Bystander Mode: Continuous loud CPR distress chime post-dispatch"
            ]
        },
        {
            "name": "7. CERAMIC SENSOR BACKPLATE & TITANIUM SKIN CONTACTS",
            "y": 3760,
            "rx": 580, "ry": 280,
            "fill": (18, 22, 32, 240), "outline": (0, 255, 200, 255),
            "side": "left",
            "tag": "LAYER 07",
            "specs": [
                "Optics Window: Dual Green (530nm) + Infrared (880nm) PPG LED Array",
                "Photodiodes: Twin large-aperture silicon PIN photodiodes",
                "Electrodes: Two Medical-Grade Titanium dry skin-contact plates",
                "Charging: 4-Pin gold plated hermetic magnetic Pogo-pin contacts"
            ]
        }
    ]

    # Draw Straps extending laterally at the base
    strap_y = 3760
    draw.polygon([
        (axis_x - 560, strap_y - 80), (axis_x - 1700, strap_y - 140),
        (axis_x - 1700, strap_y + 140), (axis_x - 560, strap_y + 80)
    ], fill=(22, 28, 38, 240), outline=(50, 70, 95, 255))
    draw.polygon([
        (axis_x + 560, strap_y - 80), (axis_x + 1700, strap_y - 140),
        (axis_x + 1700, strap_y + 140), (axis_x + 560, strap_y + 80)
    ], fill=(22, 28, 38, 240), outline=(50, 70, 95, 255))

    # Strap Texture lines
    for off in range(-1500, -650, 90):
        draw.line([(axis_x + off, strap_y - 100), (axis_x + off, strap_y + 100)], fill=(35, 45, 60, 200), width=4)
    for off in range(650, 1500, 90):
        draw.line([(axis_x + off, strap_y - 100), (axis_x + off, strap_y + 100)], fill=(35, 45, 60, 200), width=4)

    # Render Exploded Isometric Layers & Callout Annotations
    for lyr in layers:
        cy = lyr["y"]
        rx = lyr["rx"]
        ry = lyr["ry"]

        # Isometric 3D Layer Rim (Extrusion depth)
        depth = 36
        draw.ellipse([(axis_x - rx, cy - ry + depth), (axis_x + rx, cy + ry + depth)], fill=(8, 12, 18, 255), outline=(lyr["outline"][0]//2, lyr["outline"][1]//2, lyr["outline"][2]//2, 200), width=4)

        # Top Ellipse Surface
        draw.ellipse([(axis_x - rx, cy - ry), (axis_x + rx, cy + ry)], fill=lyr["fill"], outline=lyr["outline"], width=8)

        # Inner details based on layer
        if "MOTHERBOARD" in lyr["name"]:
            # Draw nRF9160 SiP Chip representation in center of PCB
            chip_w, chip_h = 160, 110
            draw.rectangle([(axis_x - chip_w, cy - chip_h), (axis_x + chip_w, cy + chip_h)], fill=(20, 20, 20, 255), outline=(240, 200, 40, 255), width=4)
            draw.text((axis_x - 120, cy - 20), "Nordic nRF9160 SiP\nLTE-M / GPS / MCU", fill=(255, 230, 80), font=font_spec)
            # Gold pin lines
            for px in range(axis_x - chip_w, axis_x + chip_w, 20):
                draw.line([(px, cy - chip_h), (px, cy - chip_h - 15)], fill=(240, 200, 40), width=3)
                draw.line([(px, cy + chip_h), (px, cy + chip_h + 15)], fill=(240, 200, 40), width=3)
            # IMU Chip
            draw.rectangle([(axis_x + 220, cy - 40), (axis_x + 320, cy + 40)], fill=(30, 30, 30), outline=(0, 255, 200), width=3)
            draw.text((axis_x + 230, cy - 15), "LSM6DSOX\nIMU Core", fill=(0, 255, 200), font=font_spec)
            # Bio-AFE Chip
            draw.rectangle([(axis_x - 320, cy - 40), (axis_x - 220, cy + 40)], fill=(30, 30, 30), outline=(255, 100, 100), width=3)
            draw.text((axis_x - 310, cy - 15), "MAX86176\nECG/PPG", fill=(255, 150, 150), font=font_spec)

        elif "CERAMIC" in lyr["name"]:
            # Optical sensor lens center
            draw.ellipse([(axis_x - 90, cy - 45), (axis_x + 90, cy + 45)], fill=(0, 0, 0, 255), outline=(0, 255, 180, 255), width=6)
            draw.ellipse([(axis_x - 40, cy - 20), (axis_x - 15, cy - 5)], fill=(0, 255, 80, 255)) # Green LED
            draw.ellipse([(axis_x + 15, cy - 20), (axis_x + 40, cy - 5)], fill=(0, 255, 80, 255)) # Green LED
            draw.ellipse([(axis_x - 12, cy + 5), (axis_x + 12, cy + 20)], fill=(180, 0, 0, 255))  # IR LED
            # Titanium Electrodes
            draw.arc([(axis_x - 360, cy - 170), (axis_x - 160, cy + 170)], 90, 270, fill=(200, 220, 240, 255), width=16)
            draw.arc([(axis_x + 160, cy - 170), (axis_x + 360, cy + 170)], 270, 90, fill=(200, 220, 240, 255), width=16)

        elif "BATTERY" in lyr["name"]:
            draw.text((axis_x - 180, cy - 25), "Li-Ion 3.7V 280mAh [1.036Wh]", fill=(0, 220, 255), font=font_desc)

        # Callout Leader Lines & Info Cards
        is_left = (lyr["side"] == "left")
        edge_x = axis_x - rx if is_left else axis_x + rx
        target_box_x = 350 if is_left else WIDTH - 2250
        box_w = 1900
        box_h = 240

        # Draw connecting leader line
        knee_x = target_box_x + box_w if is_left else target_box_x
        draw.line([(edge_x, cy), (knee_x + (50 if is_left else -50), cy)], fill=lyr["outline"], width=4)
        draw.ellipse([(edge_x - 8, cy - 8), (edge_x + 8, cy + 8)], fill=lyr["outline"])

        # Callout Card Background
        card_y = cy - box_h // 2
        draw.rectangle([(target_box_x, card_y), (target_box_x + box_w, card_y + box_h)], fill=(13, 18, 28, 245), outline=lyr["outline"], width=3)
        draw.rectangle([(target_box_x, card_y), (target_box_x + 16, card_y + box_h)], fill=lyr["outline"])

        # Card Text
        draw.text((target_box_x + 40, card_y + 20), lyr["name"], fill=(255, 255, 255), font=font_label)
        draw.text((target_box_x + box_w - 240, card_y + 24), lyr["tag"], fill=lyr["outline"], font=font_desc)

        spec_y = card_y + 80
        for s in lyr["specs"]:
            draw.text((target_box_x + 40, spec_y), "•  " + s, fill=(190, 210, 235), font=font_desc)
            spec_y += 36

    # Bottom Spec Footer
    footer_y = HEIGHT - 220
    draw.rectangle([(200, footer_y), (WIDTH - 200, footer_y + 120)], fill=(12, 16, 24, 240), outline=(40, 60, 90, 200), width=3)
    draw.text((250, footer_y + 25), "OVERALL ASSEMBLY FOOTPRINT: 41.5mm × 35.8mm × 10.9mm  |  TOTAL MASS: 37.4 GRAMS  |  INGRESS RATING: IP68 / 5 ATM", fill=(0, 255, 200), font=font_sub)
    draw.text((250, footer_y + 70), "ANTENNA EFFICIENCY: >62% (700-960MHz / 1710-2170MHz)  |  CELLULAR PROTOCOL: LTE-M / NB-IoT (3GPP Rel 14) + eCall GNSS", fill=(160, 180, 210), font=font_spec)

    print(f"Saving 8K image to {output_path}...")
    img.save(output_path, "PNG", quality=100)
    print("Done! 8K Image generated successfully.")

if __name__ == "__main__":
    out_dir = r"c:\Users\pedin\Downloads\Image gen\CardiacGuard"
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "wristband_teardown_exploded_8k.png")
    create_8k_exploded_diagram(out_file)

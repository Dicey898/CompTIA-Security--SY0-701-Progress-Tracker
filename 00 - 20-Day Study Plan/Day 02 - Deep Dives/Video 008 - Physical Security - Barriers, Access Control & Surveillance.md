# Video 008: Physical Security – Barriers, Access Control & Surveillance

**Video Link:** [▶️ Watch Video #008 on YouTube](https://www.youtube.com/watch?v=YtT8q2mUM9c&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=8)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 02 - Physical Security, Deception & Change Management|Day 02: Physical Security, Deception & Change Management]]  
**CompTIA Objective:** **1.2 Compare and contrast fundamental security concepts.**

---

## 🎯 Overview & Defense-in-Depth for Physical Security

Physical security protects personnel, hardware, networks, data, and building infrastructure from physical circumstances and events that could cause serious losses or damage. CompTIA SY0-701 evaluates physical security through a **layered defense model** (defense-in-depth): an intruder must breach outer perimeter controls, inner building controls, and room/enclosure controls before accessing critical data.

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Perimeter Layer: Fences, Gates, Bollards, Perimeter CCTV │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ 2. Facility / Building Layer: Access Vestibules, Guards│  │
│  │  ┌─────────────────────────────────────────────────┐  │  │
│  │  │ 3. Internal Room Layer: Badges, Biometrics, Locks│  │  │
│  │  │  ┌───────────────────────────────────────────┐  │  │  │
│  │  │  │ 4. Asset Layer: Locking Cabinets, Safes,  │  │  │  │
│  │  │  │    Cable Locks, Air Gaps, Faraday Shields │  │  │  │
│  │  │  └───────────────────────────────────────────┘  │  │  │
│  │  └─────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🛡️ Physical Barriers & Perimeter Controls

### 1. Fencing and Perimeter Barriers
- **Standard Fencing (3–4 ft):** Casual deterrence; directs foot traffic but does not stop deliberate intruders.
- **Security Fencing (6–8 ft):** More difficult to scale, often topped with barbed wire or razor ribbon (concertina wire) angled outwards.
- **Clear Zones:** Clearing vegetation, trees, and obstacles 20–30 feet around fences prevents concealment and climbing aids.

### 2. Anti-Ram Bollards
- **Definition:** Short, sturdy vertical posts anchored deeply into concrete, rated to withstand vehicle impact.
- **Purpose:** Prevents ram-raiding attacks where vehicles are crashed into building entrances or critical infrastructure.
- **Types:** Fixed steel/concrete bollards, retractable/hydraulic bollards (for authorized vehicular entry).

### 3. Access Control Vestibules (Mantraps)
- **Definition:** A secure physical enclosure with two interlocking doors where the second door cannot unlock until the first door closes and the occupant is successfully authenticated.
- **Primary Exam Focus:** Specifically prevents **tailgating** (unauthorized person following an authorized person without consent) and **piggybacking** (following with consent).
- **Advanced Features:** Integrated scales (weight sensors) to ensure only one person is inside; biometric scanners inside the vestibule.

### 4. Turnstiles
- **Optical Turnstiles:** Use infrared beams to detect tailgating without mechanical arms.
- **Waist-High & Full-Height Turnstiles:** Physical revolving barriers that enforce single-occupant passage, commonly paired with RFID badge readers.

---

## 🔐 Electronic, Mechanical & Biometric Access Controls

| Control Type | Mechanism | Security Strengths | Common Vulnerabilities / Weaknesses |
| :--- | :--- | :--- | :--- |
| **Mechanical Locks** | Pin-tumbler, mortise, or deadbolt mechanisms with physical keys. | Simple, no electricity required, cost-effective. | Lock picking, bumping, unauthorized key duplication. |
| **Electronic Locks** | Solenoid/magnetic locks released by key fobs, RFID/NFC cards, or PIN keypads. | Audit logging of entries, central access revocation, programmable schedules. | Power outages (fail-safe vs fail-secure design required). |
| **Biometric Access** | Fingerprint, facial geometry, iris, or retina scanners. | Cannot be borrowed, lost, or easily forged; provides strong non-repudiation. | False Acceptance Rate (FAR), False Rejection Rate (FRR), dirty sensors, privacy concerns. |
| **Physical Badges / Smart Cards** | Embedded microchip or RFID/NFC tag tapped on proximity reader. | Can be integrated with PKI certificates; easily disabled remotely when lost. | Skimming, badge cloning, theft, borrowing. |

> [!IMPORTANT]
> **Fail-Safe vs. Fail-Secure (Exam Favorite):**
> - **Fail-Safe:** In the event of a power outage or fire alarm, doors **unlock automatically** to preserve human life (evacuation priority).
> - **Fail-Secure:** In the event of power loss, doors **remain locked** to preserve confidentiality and data integrity (used on high-security server vaults where alternate egress paths exist).

---

## 📹 Surveillance, Lighting & Human Monitoring

### 1. Video Surveillance (CCTV)
- **Functions:** Serves as a **Deterrent** (visible cameras discourage attacks) and a **Detective** control (recording evidence for post-incident investigation).
- **Features:**
  - **Motion Detection:** Starts recording only upon movement to save storage bandwidth.
  - **Infrared (IR) / Night Vision:** Operates in zero-lux environments.
  - **PTZ (Pan-Tilt-Zoom):** Remotely operable to track moving intruders.

### 2. Perimeter & Security Lighting
- Eliminates shadows and hiding spots around pathways, entrances, and parking structures.
- Provides sufficient lumens for security cameras to capture high-resolution facial features.
- Overlapping light patterns ensure that if one bulb burns out, no blind spots are created.

### 3. Security Guards & Visitor Access
- **Guards:** Provide human decision-making, detect anomalous behavior, enforce visitor logging, and perform roving patrols.
- **Two-Person Integrity (Dual Custody):** Requires two authorized personnel to be simultaneously present to access highly restricted zones or enter keycodes.
- **Visitor Logs:** Records visitor name, government ID, organization, date, time-in, time-out, escort name, and business reason.

---

## 🔒 Asset & Hardware Protection

### 1. Air Gap
- **Definition:** Complete physical and logical disconnection of a computer system or network from any other network, including the internet.
- **Use Cases:** Industrial control systems (SCADA/ICS), classified military networks, critical infrastructure root CAs.
- **Vulnerabilities:** Physical access via removable media (USB drives), insider threats, advanced acoustic/electromagnetic side-channel attacks (e.g., Stuxnet).

### 2. Faraday Cages & Faraday Bags
- **Faraday Cage:** An enclosure formed by conductive mesh or continuous metal that blocks electromagnetic fields (EMF) and radio frequency (RF) signals.
- **Faraday Bag:** A portable shielded pouch used by digital forensics teams to isolate seized mobile devices from receiving remote wipe commands via cellular or Wi-Fi networks.
- **TEMPEST:** Government/military standards designed to prevent eavesdropping on emanations (electromagnetic radiation from monitors and cables).

### 3. Physical Device Protections
- **Cable Locks (Kensington Locks):** Metal cables securing laptops and workstations to permanent furniture, preventing opportunistic theft.
- **Locking Cabinets & Server Racks:** Individual perforated metal cages securing servers within a shared data center colocation.
- **Safes and Vaults:** Fire-rated, heavy-duty containers for cryptographic hardware tokens, offline backup tapes, and root CA private keys.
- **Screen Filters / Privacy Filters:** Polarized plastic sheets attached to monitors that narrow the viewing angle, blocking **shoulder surfing** and visual eavesdropping from side angles.

---

## 🌡️ Environmental & Facility Controls

- **HVAC (Heating, Ventilation, Air Conditioning):**
  - **Temperature:** Maintained between 64°F and 81°F (18°C–27°C) to prevent thermal shutdown of servers.
  - **Humidity:** Maintained between 40% and 60% relative humidity.
    - *Too low (< 40%):* Causes static electricity and Electrostatic Discharge (ESD).
    - *Too high (> 60%):* Causes condensation and hardware corrosion.
- **Fire Suppression Systems:**
  - **Dry-Pipe Sprinklers:** Water is kept out of the pipes until a heat detector triggers, preventing accidental water leakage on servers.
  - **Clean Agent Systems (FM-200, Novec 1230, Inergen):** Displaces oxygen or interrupts the chemical reaction of fire without water, leaving no toxic residue and causing zero damage to electronic servers.

---

## ⚠️ Exam Traps & Real-World Nuances

1. **Access Control Vestibule vs. Turnstile:** If an exam question asks what physical control prevents someone from following an authorized employee through a door, the answer is an **Access Control Vestibule (Mantrap)**. A standard door with a badge reader does *not* prevent tailgating.
2. **Air Gap vs. Firewall:** A firewall is a *logical* control; an **Air Gap** is physical/logical separation where no physical network cable or wireless signal connects the machine to any external network.
3. **Faraday Bag vs. Privacy Screen:** A Faraday bag stops *electromagnetic/RF signals* (preventing remote wipe). A privacy screen stops *visual shoulder surfing*.


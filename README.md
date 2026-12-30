# CSA07 – Computer Networks | Assignment 1 (CO1) — Tasks A1–A4

**Course:** CSA07 (`CSA0712`) – Computer Networks  
**Term:** HS1 Dec – Mar 2027 (UG) | SIMATS – Saveetha Institute of Medical and Technical Sciences  
**Topic:** Physical Layer & Communication Basics (Multi-Block Educational Campus Case Study)  
**Repository:** https://github.com/srikrishnaa-cloud/CSA07-192511435-Assignment1  
**Scope in this workspace:** **VStudy Sessions #5–#8** → **Part A: Tasks A1, A2, A3, and A4** (21 of 50 marks; Task A5 and Part B B1–B4 are not yet assigned in Sessions #5–#8).

---

## Student & Environment Information

| Field | Details |
| :--- | :--- |
| **Student Name** | Srikrishna P |
| **Register Number** | `192511435` |
| **Operating System** | Microsoft Windows 11 Home Single Language |
| **Python Version** | Python 3.14.0 |
| **Cisco Packet Tracer** | 9.0.1 (`C:\Program Files\Cisco Packet Tracer 9.0.1` — installed; used for Part B / lab practice) |
| **Wireshark** | Not currently installed (not required for Tasks A1–A4) |
| **Libraries Used** | `python-docx 1.2.0`, `matplotlib 3.10.8`, `Pillow 12.0.0`, stdlib `ipaddress` |

---

## Repository Structure

```text
CSA07-192511435-Assignment1/
├── README.md
├── Task01_Components_and_Requirements/     # Session #5 (Task A1 – 7 marks)
│   ├── Task01_Report.md
│   ├── capacity_calc.py
│   └── capacity_chart.png
├── Task02_Models_Topologies_and_Standards/ # Sessions #5–#6 (Task A2 – 5 marks)
│   ├── Task02_Report.md
│   ├── topologies_diagram.png
│   └── osi_encapsulation_diagram.png
├── Task03_Media_Ethernet_and_5G/           # Session #7 (Task A3 – 5 marks)
│   ├── Task03_Report.md
│   ├── ethernet_calc.py
│   ├── ethernet_frame_diagram.png
│   └── media_comparison_chart.png
├── Task04_Campus_Design_and_Addressing/    # Session #8 (Task A4 – 4 marks)
│   ├── Task04_Report.md
│   ├── subnet_check.py
│   ├── subnet_check_output.txt
│   └── campus_network_topology.png
└── reports/
    ├── CSA07_CO1_Assignment1_Tasks_A1-A4_Srikrishna_P_192511435.docx
    ├── CSA07_Session5_Tasks_A1-A2_Srikrishna_P_192511435.docx
    ├── CSA07_Task01_A1_Srikrishna_P_192511435.docx
    ├── CSA07_Task02_A2_Srikrishna_P_192511435.docx
    ├── CSA07_Task03_A3_Srikrishna_P_192511435.docx
    └── CSA07_Task04_A4_Srikrishna_P_192511435.docx
```

---

## How to Run the Programs

Run any script from the repository root using Python 3:

```powershell
# Task A1 – Lab uplink capacity & shared-hub analysis
python Task01_Components_and_Requirements/capacity_calc.py

# Task A3 – Ethernet 1,500-byte payload timing, overhead & 5G wavelength math
python Task03_Media_Ethernet_and_5G/ethernet_calc.py

# Task A4 – Complete-the-Code IPv4 subnet membership check (TODO 1)
python Task04_Campus_Design_and_Addressing/subnet_check.py
```

To regenerate all diagrams and `.docx` reports, run `python build_assets.py` (if present in scratch/generator script) or view the pre-generated files directly in each folder and `reports/`.

---

## Per-Task Result Summary (Sessions #5–#8)

| Session | Date | Task | Marks | Key Result |
| :--- | :--- | :--- | ---: | :--- |
| **#5** | Mon 2026-12-28 | **Task A1** – Components, Classification & Link Capacity | 7 | 40-PC lab @ 70% active (28 PCs × 3 Mbps) = **84 Mbps offered**; 100 Mbps @ 70% supports **70 Mbps (inadequate)**; minimum **120 Mbps** → recommend **1 Gbps uplink**. Shared hub equal share = **3.57 Mbps/host** (ideal ceiling). |
| **#5–#6** | Mon 2026-12-28 | **Task A2** – Topologies, OSI Model & Standards | 5 | Evaluated Bus, Star, Ring, Mesh, Tree with failure impact. Recommended **Star** (lab floor) + **Hierarchical Tree with redundant fibre** (campus backbone). Mapped 7-layer OSI laptop→printer trace and OSI vs TCP/IP + troubleshooting ACA. |
| **#7** | Wed 2026-12-30 | **Task A3** – Transmission Media, Ethernet & 5G | 5 | Media matrix & choices: **Cat 6 UTP** (70 m lab), **Single-Mode Fibre OS2** (500 m DC link), **Outdoor Wi-Fi 6 + P2P backhaul** (temp event). 1,500 B payload @ 1 Gbps = **12.00 µs** (L1 wire efficiency **97.53%** before IP/TCP headers). Evaluated 5G eMBB/URLLC/mMTC vs Wi-Fi & fibre. |
| **#8** | Wed 2026-12-30 | **Task A4** – Campus Design & IPv4 Addressing | 4 | Labelled hierarchical layout for Admin, Eng, Library, DLC, Hostels 1 & 2, and Data Centre with redundant 10G SMF core. `192.168.10.25/24` & `192.168.20.50/24` are in **different subnets**; gateway `192.168.20.1` is invalid (off-subnet). `subnet_check.py` executed → `True, False, True`; modified test (`192.168.11.50/24`) → `False`. |

*Note: All calculations and Python scripts were executed locally in Python 3.14.0. No fabricated screenshots, Packet Tracer captures, or unrun Wireshark logs are included. Session #5/#6/#8 in-class activity proofs (if required separately by faculty) must be uploaded from actual classroom participation.*

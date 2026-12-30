# Task A1 – Understand the Network and Its Communication Requirements

- **Course:** CSA07 (`CSA0712`) – Computer Networks | Assignment 1 – CO1
- **Session:** Session #5 (Mon 2026-12-28, 12:00–13:30)
- **Student:** Srikrishna P (`192511435`)
- **Marks:** 7 Marks | **Bloom’s Level:** K5 – Evaluate

---

## A1.1 – Identify the Network Components (3 Marks)

### 1. Case-Study Component Inventory & Classification

The multi-block educational campus in Chennai comprises an **Administrative Block**, **Engineering Block**, **Library**, **Digital-Learning Centre (DLC)**, **two Student Hostels**, and a **Data Centre** (Admin–DC: ~500 m; Library–DC: ~300 m; 600 wired desktops, 250 peak wireless devices, printers, lab systems, servers, APs).

| Component | Classification | Primary Role in the Campus Network | Example in Case Study |
| :--- | :--- | :--- | :--- |
| Desktop PCs (600) | End Device (Host) | Originate/consume network traffic for coursework, browsing, and file access | Admin & Engineering lab workstations |
| Laptops, Tablets, Smartphones (250 peak) | End Device (Host) | Mobile wireless client endpoints | Students in Library, DLC, and Hostels |
| Network Printers | End Device (Shared Peripheral) | Receive spooled print jobs over IP (IPP / Port 9100) | Shared lab & Admin floor printers |
| Campus Servers | End Device (Server) | Host centralised files, DNS, DHCP, LMS, authentication, and web services | Data Centre file/LMS/AAA servers |
| Lab Systems / Future IoT Endpoints | End Device (Host) | Specialised research/teaching nodes and planned 5G monitoring sensors | Engineering labs, smart-campus sensors |
| Access Switches (Layer 2) | Intermediary Device | Connect wired PCs, printers, and APs in a star topology; forward frames via MAC table | 48-port Gigabit PoE+ switch per lab |
| Distribution / Core Switches (Layer 2/3) | Intermediary Device | Aggregate building traffic, enforce VLANs/QoS, and switch high-speed fibre backbones | Redundant core L3 switches in Data Centre |
| Routers / Layer-3 Gateway | Intermediary Device | Interconnect IP subnets/VLANs, route packets between blocks & ISP WAN, apply NAT/ACLs | Campus edge router & firewall pair |
| Wireless Access Points (APs) | Intermediary Device | Bridge IEEE 802.11 radio clients onto the wired IEEE 802.3 Ethernet LAN | Ceiling-mounted Wi-Fi 6 APs in Library/Hostels |
| Transmission Links (Copper, Fibre, Radio) | Transmission Medium | Carry electrical, optical, or RF signals between devices | Cat 6 UTP (inside labs), SMF fibre (300–500 m), Wi-Fi |
| Network Interface Card (NIC) | Host Interface Hardware | Adapts host bus to physical medium; stores unique 48-bit MAC address; handles framing/encoding | 1 Gbps RJ-45 NIC on desktops; Wi-Fi 6 card on laptops |
| Network Software | Software Stack & Tools | OS TCP/IP stack, NIC drivers, client/server apps (SMB/HTTP/DNS), SNMP/NMS monitoring | Windows/Linux networking, WLC, Wireshark/CLI |

### 2. Roles of NIC, Transmission Medium, and Network Software

- **Network Interface Card (NIC):** Connects each host to the network medium, owns a burned-in 48-bit MAC address (OUI + device ID), performs Ethernet framing/CRC generation and speed/duplex auto-negotiation (e.g., 1000BASE-T full-duplex), and buffers packets via DMA.
- **Transmission Medium:** Provides the physical pathway—copper twisted-pair (differential voltage), optical fibre (modulated light pulses via total internal reflection), or wireless RF spectrum—determining maximum distance, bandwidth, attenuation, and interference immunity.
- **Network Software:** Combines the OS kernel’s protocol stack (TCP/IP, IPv4/IPv6, ARP), NIC device drivers, application services (HTTP/HTTPS, SMB file sharing, DNS, DHCP), and management/security tools (SSH, SNMP, Wireless LAN Controller software, firewalls) to coordinate reliable communication and monitoring.

### 3. End-to-End Sequence: Student Accessing a File on the Campus Server

1. **Application Layer (Student PC):** The student requests a file via a browser or file explorer (e.g., SMB/HTTPS GET request).
2. **Protocol Stack Encapsulation:** The OS segments data with TCP (source/destination ports), adds IP headers (source PC IP → Data Centre server IP), and checks if the server is in the same subnet via the subnet mask.
3. **Layer-2 Framing & ARP:** Because the server resides in the Data Centre VLAN (remote subnet), the PC uses ARP to resolve its **default gateway’s MAC address** (not the server’s MAC), encapsulates the IP packet into an Ethernet frame, and computes the CRC-32 FCS.
4. **NIC & Physical Signalling:** The PC NIC converts the frame bits into electrical signals transmitted over Cat 6 UTP to the laboratory access switch.
5. **Switching & Routing:** The access switch learns the PC’s source MAC and forwards the frame via its fibre uplink to the distribution/core switch. The Layer-3 gateway/router strips the L2 header, inspects the destination IP, routes the packet onto the Data Centre VLAN, and re-encapsulates it with the server’s MAC address as the new destination.
6. **Server Decapsulation & Response:** The server NIC verifies the FCS and hands the frame up the OS stack, where headers are removed layer by layer. The file-server application validates permissions, reads the requested file, and returns it along the reverse path.

### 4. Recommended Device Combination for Lab LAN → Campus Backbone

- **48-port Managed Gigabit Ethernet PoE+ Access Switch** (supports 40 lab PCs + 1–2 network printers + 1–2 Wi-Fi APs with PoE + spare growth ports) with **dual 1G/10G SFP/SFP+ fibre uplinks** (link aggregation / redundancy).
- **Structured Cat 6 UTP horizontal cabling** (<100 m) inside the lab terminating at a patch panel in the lab rack.
- **Layer-3 Distribution/Core Switch Pair** in the building/Data Centre receiving **single-mode optical fibre (OS2)** uplinks, connected to the **campus router/firewall** and server farm.

---

## A1.2 – Classify Networks and Connections (2 Marks)

### 1. Geographical Coverage & Ownership Classification

| Category | Typical Range | Typical Ownership | Campus Relevance |
| :--- | :--- | :--- | :--- |
| **PAN** (Personal Area Network) | ~1–10 m | Individual | Student Bluetooth earbuds, laptop–phone hotspot |
| **LAN** (Local Area Network) | Room / Building / Campus (≤ a few km) | Single organisation (University) | **Primary campus classification** — all 6 blocks + Data Centre interconnected privately |
| **MAN** (Metropolitan Area Network) | City / Metro (5–50 km) | ISP / Telecom / Municipal | Optional metro fibre ring if university links another Chennai branch campus |
| **WAN** (Wide Area Network) | Regional / National / Global (>50 km) | Telecom carriers / Tier-1 ISPs | Upstream Internet leased line, cloud LMS, remote research networks |

**Campus verdict:** The university’s internal infrastructure across the six blocks in Chennai is a **privately owned Campus LAN** (multi-building Ethernet + Wi-Fi). Its external connectivity to the Internet or other campuses traverses an ISP-provided **MAN/WAN** link.

### 2. Point-to-Point vs. Multipoint Connections

- **Point-to-Point:** Dedicated link connecting exactly two endpoints (full capacity unshared by third nodes). *Campus examples:* Admin Block ↔ Data Centre fibre uplink (500 m); Library ↔ Data Centre fibre uplink (300 m); Core Router ↔ ISP edge router.
- **Multipoint (Shared):** A single communication medium shared by three or more devices, requiring media access control (e.g., CSMA/CD or CSMA/CA). *Campus examples:* Legacy Ethernet hub or coax bus segment; a Wi-Fi AP radio channel shared by student phones/laptops inside a library zone.

### 3. Wired vs. Wireless Recommendation by Location

| Location | Mobility Need | Bandwidth Need | Reliability & Interference | Install Cost (per drop) | Expected User Density | Recommendation & Justification |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Laboratories** | Low (fixed desktops) | High (code, VMs, CAD, large lab files) | Very high (deterministic, zero RF contention) | Moderate upfront; long lifespan | Medium–High (40 fixed PCs/lab) | **Wired Cat 6 Ethernet (1 Gbps)** primary; optional AP for instructor/BYOD laptops. |
| **Library** | High (roaming readers & laptops) | Moderate–High (PDFs, video lectures) | Moderate on Wi-Fi (needs channel planning) | Lower than cabling every seat; PoE AP runs | High (crowded peak study zones) | **Hybrid: Wired** for catalog/staff PCs & printers + **High-density Wi-Fi 6 (5 GHz primary)** for mobile users. |
| **Student Hostels** | High (phones, laptops in rooms/halls) | Moderate–High (evening streaming/downloads) | Variable if walls attenuate RF | High to wire every bed; moderate for per-floor APs | Very High (evening peak contention) | **Hybrid: Managed Wi-Fi 6** (dense per-corridor/room-group APs) + **optional wired drops** in study rooms/desks; fibre backhaul to core. |

---

## A1.3 – Estimate the Required Link Capacity (2 Marks)

Executed calculation script: [`capacity_calc.py`](./capacity_calc.py) (Python 3.14.0).

### 1. Offered Load & 100 Mbps Adequacy Evaluation

- **Total systems in lab:** 40
- **Peak simultaneous activity:** 70% → $40 \times 0.70 = \mathbf{28\text{ active systems}}$
- **Average offered rate per active system:** 3 Mbps
- **Aggregate offered traffic:** $28 \times 3\text{ Mbps} = \mathbf{84\text{ Mbps}}$
- **Usable capacity of 100 Mbps uplink at 70% target utilisation:** $100 \times 0.70 = \mathbf{70\text{ Mbps}}$
- **Actual utilisation on 100 Mbps uplink:** $\frac{84}{100} \times 100\% = \mathbf{84\%}$
- **Verdict:** **INADEQUATE** — 84 Mbps exceeds the 70 Mbps target budget by 14 Mbps, leaving little burst headroom and causing queueing delay/evening slowdowns.
- **Minimum link capacity for $\le 70\%$ utilisation:** $\frac{84}{0.70} = \mathbf{120\text{ Mbps}}$
- **Recommended uplink:** **1 Gbps Ethernet** (next standard IEEE 802.3 speed above 120 Mbps). At 84 Mbps peak offered load, utilisation is **8.4%**, accommodating bursty file transfers, protocol overhead, backups, and expansion (e.g., to 60+ PCs).

### 2. Alternative Concept Analysis: Shared 100 Mbps Hub vs. Switched Full-Duplex LAN

- **Collision domain & contention:** A legacy 100 Mbps Ethernet hub places all 40 ports into **one single collision domain** running **half-duplex CSMA/CD**. When multiple PCs transmit simultaneously, frames collide, jam signals are broadcast, and hosts invoke binary exponential backoff—sharply reducing usable throughput and raising jitter.
- **Idealised average bandwidth per active system (28 active hosts):**
  $$\frac{100\text{ Mbps}}{28} = \mathbf{3.57\text{ Mbps/host}}$$
  *(Theoretical ceiling only; once CSMA/CD collisions, frame headers, IFG, and retransmissions are subtracted, effective throughput often falls below 3 Mbps per host under load.)*
- **Comparison with Switched Full-Duplex Ethernet:**

| Measure | Shared 100 Mbps Hub (Half-Duplex) | Switched 1 Gbps LAN (Full-Duplex) |
| :--- | :--- | :--- |
| **Collision Domains** | 1 shared domain across all 40 PCs | 40 isolated domains (1 per port; zero classic collisions) |
| **Simultaneous TX/RX** | No (half-duplex) | Yes (simultaneous 1 Gbps TX + 1 Gbps RX per port) |
| **Bandwidth per Active Host** | ≤ 3.57 Mbps ideal (lower with collisions) | Up to 1 Gbps port rate (shared only at uplink; ~35.7 Mbps avg on 1G uplink) |
| **Scalability & Latency** | Degrades sharply as active hosts grow | Scales smoothly; deterministic low latency |
| **Cost** | Lowest (obsolete technology) | Low–Moderate (standard managed switches) |

![Task A1 Lab Capacity Chart](./capacity_chart.png)

### Verified Python Output (`capacity_calc.py`)

```text
=== TASK A1.3: LABORATORY UPLINK CAPACITY ANALYSIS ===
Total lab systems             : 40
Active ratio (peak)           : 70%
Active systems                : 28
Average rate per active PC    : 3.00 Mbps
Aggregate offered traffic     : 84.00 Mbps

100 Mbps uplink @ 70% target  : 70.00 Mbps usable
Actual 100 Mbps utilisation   : 84.00% (target <= 70%)
100 Mbps adequate?            : NO (INADEQUATE)
Minimum required capacity     : 120.00 Mbps
Recommended standard uplink   : 1000 Mbps (1 Gbps Ethernet)
Peak utilisation on 1 Gbps    : 8.40%

=== ALTERNATIVE CONCEPT ANALYSIS: SHARED 100 Mbps HUB ===
Shared hub total bandwidth    : 100.00 Mbps (half-duplex, 1 collision domain)
Active sharing hosts          : 28
Ideal equal share per host    : 3.57 Mbps (before collisions/overhead)
Switched 1 Gbps full-duplex   : 1000 Mbps TX + 1000 Mbps RX per port (subject to uplink)
Shared hub deficit vs 3 Mbps  : +0.57 Mbps ideal margin (eroded by CSMA/CD)
```

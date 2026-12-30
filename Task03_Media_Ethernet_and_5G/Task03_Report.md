# Task A3 – Evaluate Transmission Media, Ethernet and 5G

- **Course:** CSA07 (`CSA0712`) – Computer Networks | Assignment 1 – CO1
- **Session:** Session #7 (Wed 2026-12-30, 08:00–09:30)
- **Student:** Srikrishna P (`192511435`)
- **Marks:** 5 Marks | **Bloom’s Level:** K5 – Evaluate

---

## A3.1 – Choose the Transmission Medium (2 Marks)

### 1. Transmission Medium Comparison Matrix

| Criterion | UTP Twisted-Pair (Cat 5e / 6 / 6A) | Coaxial Cable (50 Ω / 75 Ω) | Optical Fibre (MMF / SMF) | Wireless (Wi-Fi / P2P / 5G) |
| :--- | :--- | :--- | :--- | :--- |
| **Max Standard Distance** | **100 m** channel limit (Cat 6 10G ≤ 55 m; Cat 6A 10G ≤ 100 m) | ~185–500 m (legacy LAN); km with RF amps | MMF (OM3/OM4): 300–550 m @ 10G; **SMF (OS2): 10–40+ km** | Wi-Fi: ~30–100 m indoors; P2P/5G: 100 m – several km (LOS) |
| **Bandwidth / Capacity** | 1 Gbps (Cat 5e/6) to 10 Gbps (Cat 6A) | Up to ~6 GHz RF spectrum (DOCSIS) | **10G / 40G / 100G+ (Tbps potential)** | Shared tens of Mbps to multi-Gbps peak (variable) |
| **EMI Immunity** | Moderate (differential twisting helps; vulnerable near motors/HV) | Good (braided shield) | **Complete immunity** (non-conductive glass/plastic) | **Vulnerable** (RF interference, congestion, multipath) |
| **Attenuation** | Moderate–High over >100 m | Moderate | **Very Low** (~0.2–0.4 dB/km on SMF) | High (walls, foliage, rain, free-space loss) |
| **Security** | Moderate (physical tap/EM leakage possible) | Moderate | **Very High** (hard to tap without detectable light loss) | Lower (open broadcast — requires WPA3 / encryption) |
| **Installation Cost** | **Low** (easy termination, RJ-45, PoE) | Moderate (bulky connectors; largely legacy) | Higher (trenching, splicing, SFP optics) | **Lowest** for temporary/mobile spaces (no trenching) |
| **Maintenance Cost** | Low | Moderate (legacy spares rarer) | Low once buried; specialised repair splicer if cut | Low–Moderate (AP tuning, spectrum/weather checks) |

### 2. Scenario Recommendations

1. **(i) Computers within a laboratory over 70 m → Cat 6 UTP (or Cat 6A for future 10G).**
   - 70 m sits safely inside the IEEE 802.3 **100 m channel limit**. Supports 1 Gbps effortlessly (Cat 6A guarantees 10 Gbps at 70 m), delivers PoE for APs/IP phones, and keeps cabling/NIC costs low.
2. **(ii) Data Centre to a building 500 m away → Single-Mode Optical Fibre (OS2, e.g., 10GBASE-LR).**
   - 500 m exceeds copper’s 100 m limit by 5×. Single-mode fibre avoids ground-potential differences/lightning surges between buildings, is immune to EMI, offers minimal attenuation, high security, and seamless upgrades from 10G → 40G/100G without pulling new cables. *(OM3 MMF supports 10G only to ~300 m, making SMF the safest choice at 500 m.)*
3. **(iii) Temporary outdoor event area → Outdoor Managed Wi-Fi (IEEE 802.11ax) with Point-to-Point wireless (or temporary fibre) backhaul.**
   - Avoids costly/slow trenching for a short-term event, immediately serves mobile student devices, and scales with high-density directional APs + WPA3 security. Coaxial cable is reserved for legacy/specialised RF/cable-TV links rather than modern campus LANs.

![Transmission Media Comparison Chart](./media_comparison_chart.png)

---

## A3.2 – Ethernet Frame and Interface Configuration (2 Marks)

### 1. MAC Address & IEEE 802.3 Ethernet Frame Fields

- **MAC Address (48-bit / 6 bytes):** Hardware Layer-2 identifier assigned to each NIC (24-bit OUI vendor prefix + 24-bit unique NIC ID). Used by Ethernet switches to learn ports and deliver frames within the local broadcast domain (VLAN).
- **Frame Fields (Standard Ethernet II + L1 framing):**
  - **Preamble (7 B):** Alternating `10101010` pattern so receiver clock synchronises.
  - **Start Frame Delimiter – SFD (1 B):** `10101011`, marks exact start of Destination MAC.
  - **Destination MAC (6 B):** Next-hop NIC address (unicast, broadcast `FF:FF:FF:FF:FF:FF`, or multicast).
  - **Source MAC (6 B):** Sending NIC address (used by switches to build MAC tables).
  - **EtherType / Length (2 B):** Identifies encapsulated L3 protocol (e.g., `0x0800` IPv4, `0x0806` ARP, `0x86DD` IPv6) or length in IEEE 802.3. *(Optional IEEE 802.1Q VLAN tag adds 4 B.)*
  - **Payload / Data (46–1,500 B):** Encapsulated IP packet (padded to 46 B if shorter so minimum L2 frame is 64 B).
  - **Frame Check Sequence – FCS (4 B):** CRC-32 checksum to detect corrupted frames (dropped silently at L2).
  - **Inter-Frame Gap – IFG (12 B equivalent / 96 bit times):** Mandatory silence between consecutive frames for receiver recovery.

![IEEE 802.3 Ethernet Frame Diagram](./ethernet_frame_diagram.png)

### 2. Ideal Payload Transmission Time (1,500 Bytes @ 1 Gbps)

Ignoring all framing and protocol overhead:
$$t_{\text{payload}} = \frac{1{,}500\text{ bytes} \times 8\text{ bits/byte}}{1{,}000{,}000{,}000\text{ bps}} = \frac{12{,}000}{10^9}\text{ s} = 12{,}000\text{ ns} = \mathbf{12.00\ \mu s}$$

### 3. Why Observed File-Transfer Rate < Nominal 1 Gbps

- **L1/L2 Framing Overhead:** Adding 14 B header + 4 B FCS + 8 B Preamble/SFD + 12 B IFG = **1,538 bytes on the wire** (`12.304 µs`), capping pure L2 payload rate at **975.29 Mbps (97.53%)** (or **972.76 Mbps** with a 4 B 802.1Q VLAN tag).
- **Higher-Layer Protocol Overhead:** IPv4 (20 B) + TCP (20 B) reduce payload MSS to 1,460 B → max TCP goodput drops to **949.28 Mbps (94.93%)** even before TCP options (e.g., timestamps), ACKs, TLS, and SMB/HTTP headers.
- **TCP Dynamics & Impairment:** Slow start, congestion control, window scaling limits over high RTT, and packet loss retransmissions reduce sustained throughput.
- **Host Performance Limits:** Storage read/write speed (HDD/SSD), CPU interrupts, OS buffer sizes, and antivirus scanning often bottleneck before the wire does.
- **Full-Duplex & Auto-Negotiation:** Full-duplex allows simultaneous TX and RX (1 Gbps each way) with no collisions; IEEE 802.3 auto-negotiation agrees on the highest common speed/duplex. A mismatch (e.g., one side forced 1000/Full, other falling back to Half-Duplex) triggers late collisions, FCS errors, and drastic throughput collapse.

Verified output from [`ethernet_calc.py`](./ethernet_calc.py) (Python 3.14.0):

```text
=== TASK A3.2: ETHERNET FRAME TIMING (1 Gbps, 1500 B PAYLOAD) ===
Link rate                        : 1 Gbps (1,000,000,000 bps)
Payload size                     : 1500 bytes = 12,000 bits
Ideal payload tx time            : 12,000 ns = 12.00 us

L2 Ethernet II frame (no VLAN)   : 1518 bytes -> 12.144 us
L1 wire total (+8B pre/SFD,+12B IFG): 1538 bytes -> 12.304 us
Max theoretical L2 payload rate  : 975.29 Mbps (97.53% eff.)
Max L2 payload rate (with 802.1Q): 972.76 Mbps (97.28% eff.)
Max TCP/IPv4 goodput (1460 B MSS): 949.28 Mbps (94.93% eff.)
```

---

## A3.3 – Introduction to 5G Networks (1 Mark)

### 1. Core 5G Service Categories & Architecture

Per 3GPP / IMT-2020 (and lecture slides `3.Transmission_Media_Ethernet_5G.pptx`: UE → gNB → Fibre/Wireless Transport → 5G Core (5GC)):
- **eMBB (Enhanced Mobile Broadband):** Very high peak data rates (multi-Gbps) for 4K/8K video, cloud gaming, AR/VR, and crowded hotspots.
- **URLLC (Ultra-Reliable Low-Latency Communication):** Target air-interface latency ≤ 1 ms and ultra-high reliability (~99.9999%) for mission-critical robotics, control, and autonomous systems.
- **mMTC (Massive Machine-Type Communication):** Ultra-dense low-power IoT (~1 million devices/km²) for smart meters, sensors, and asset tracking.
- *(5G NR also introduces the **SDAP** layer above PDCP for QoS flow mapping and supports **network slicing** and **beamforming / Massive MIMO**.)*

### 2. Two Campus Uses of 5G

1. **AR/VR Engineering & Outdoor High-Density Broadband (eMBB):** Supports immersive virtual lab simulations, 4K lecture streaming, and high-capacity coverage across courtyards/sports grounds where Wi-Fi AP density is impractical.
2. **Smart-Campus IoT & Remote Robotics Labs (mMTC + URLLC):** Connects hundreds of low-power energy/air-quality/occupancy sensors (mMTC) and enables low-latency mobile robotics or remote-equipment monitoring (URLLC).

### 3. 5G vs. Conventional Campus Wi-Fi & Protocol Coexistence

| Feature | Campus Wi-Fi (IEEE 802.11ax / Wi-Fi 6) | 5G (3GPP NR Cellular) |
| :--- | :--- | :--- |
| **Spectrum** | Unlicensed (2.4 / 5 / 6 GHz) — free, prone to interference | Licensed / shared spectrum — tightly managed |
| **Coverage & Mobility** | Local (30–100 m per AP); basic roaming | Wide-area macro/small cells; seamless high-speed handoff |
| **Cost & Management** | Low CapEx/OpEx; campus IT owns & manages fully | Higher CapEx/licensing or carrier subscription; SIM/eSIM auth |
| **Device Ecosystem** | Native on every laptop, PC, printer, phone | Phones/tablets native; laptops/desktops need 5G modems/dongles |

**Why 5G does NOT eliminate Ethernet, IP, or higher-layer protocols:** 5G replaces only the **last-hop radio access + cellular core**. Every 5G base station (**gNB**) relies on **optical fibre / Ethernet backhaul** to reach the core and Data Centre, and all user traffic still runs over **IP (increasingly IPv6 for massive IoT scale)**, **TCP/UDP**, **DNS/DHCP**, and **HTTP/TLS**. Actual 5G throughput always depends on allocated spectrum, signal conditions, cell load, and deployment architecture.

---

## Alternative Concept Analysis: Optical Fibre vs. 5G Wireless for a 500 m Building Backbone

| Criterion | Single-Mode Optical Fibre (OS2) | 5G Wireless Link (Sub-6 / mmWave 28 GHz) |
| :--- | :--- | :--- |
| **Capacity** | Dedicated **10G / 40G / 100G+** per fibre pair | Shared/variable (hundreds of Mbps to low Gbps, cell-load dependent) |
| **Latency & Jitter** | Deterministic, **sub-millisecond** (~2.5 µs propagation over 500 m!) | Higher & variable (scheduling, HARQ, radio conditions) |
| **Interference / Weather** | **Zero** EMI, RF, or rain attenuation | mmWave ($\lambda = 1.07\text{ cm}$ @ 28 GHz) suffers severe wall/rain/foliage loss |
| **Mobility** | Fixed endpoints only | Supports mobile endpoints / portable relocatable sites |
| **Deployment Time** | Longer (ducting/trenching/permits) | **Fast** (pole/rooftop mount, no digging) |
| **Recurring Cost** | Minimal (owned passive glass) | Spectrum/carrier data plan or managed SLA recurring OpEx |
| **Resilience** | Immune to RF jamming; vulnerable only to physical dig-ups | Immune to trench cuts; vulnerable to storms/obstructions/power |

**Recommendation:** Use **Single-Mode Optical Fibre** as the **primary 500 m building backbone** for deterministic capacity, ultra-low latency, and future scalability. Treat **5G** as a **complementary / failover backup link** (for route diversity against fibre cuts), outdoor/mobile access, or a temporary bridge while ducts are being constructed.

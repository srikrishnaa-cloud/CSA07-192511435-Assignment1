"""Task A3.2 & A3.3 - Ethernet Payload Timing, Overhead & 5G Wavelength Calculations.

Student : Srikrishna P (192511435)
Course  : CSA07 - Computer Networks
"""

def main():
    link_bps = 1_000_000_000  # 1 Gbps
    payload_bytes = 1500

    # Pure payload time (ignoring all overhead)
    payload_bits = payload_bytes * 8
    payload_time_s = payload_bits / link_bps
    payload_time_ns = payload_time_s * 1e9
    payload_time_us = payload_time_s * 1e6

    # Layer-2 Ethernet II frame (no 802.1Q VLAN tag): DA(6)+SA(6)+Type(2)+Payload(1500)+FCS(4)
    l2_header_fcs = 6 + 6 + 2 + 4
    l2_frame_bytes = l2_header_fcs + payload_bytes
    l2_time_us = (l2_frame_bytes * 8 / link_bps) * 1e6

    # Layer-1 wire occupancy: Preamble(7)+SFD(1) + L2 frame + IFG(12 bytes = 96 bit times)
    preamble_sfd = 8
    ifg_bytes = 12
    l1_total_bytes = preamble_sfd + l2_frame_bytes + ifg_bytes
    l1_time_us = (l1_total_bytes * 8 / link_bps) * 1e6

    # With 802.1Q VLAN tag (+4 bytes)
    l1_vlan_bytes = l1_total_bytes + 4
    max_l2_payload_mbps = (payload_bytes / l1_total_bytes) * 1000.0
    max_l2_payload_vlan_mbps = (payload_bytes / l1_vlan_bytes) * 1000.0

    # Subtract IPv4 (20 B) + TCP (20 B) headers -> 1460 B TCP MSS (no TCP options)
    tcp_mss_bytes = payload_bytes - 20 - 20
    max_tcp_goodput_mbps = (tcp_mss_bytes / l1_total_bytes) * 1000.0

    print("=== TASK A3.2: ETHERNET FRAME TIMING (1 Gbps, 1500 B PAYLOAD) ===")
    print(f"Link rate                        : {link_bps / 1e9:.0f} Gbps ({link_bps:,} bps)")
    print(f"Payload size                     : {payload_bytes} bytes = {payload_bits:,} bits")
    print(f"Ideal payload tx time            : {payload_time_ns:,.0f} ns = {payload_time_us:.2f} us")
    print()
    print(f"L2 Ethernet II frame (no VLAN)   : {l2_frame_bytes} bytes -> {l2_time_us:.3f} us")
    print(f"L1 wire total (+8B pre/SFD,+12B IFG): {l1_total_bytes} bytes -> {l1_time_us:.3f} us")
    print(f"Max theoretical L2 payload rate  : {max_l2_payload_mbps:.2f} Mbps ({payload_bytes/l1_total_bytes*100:.2f}% eff.)")
    print(f"Max L2 payload rate (with 802.1Q): {max_l2_payload_vlan_mbps:.2f} Mbps ({payload_bytes/l1_vlan_bytes*100:.2f}% eff.)")
    print(f"Max TCP/IPv4 goodput (1460 B MSS): {max_tcp_goodput_mbps:.2f} Mbps ({tcp_mss_bytes/l1_total_bytes*100:.2f}% eff.)")
    print("Note: Real file transfers are further lowered by TCP ACKs, congestion control,")
    print("      options (e.g., timestamps +12 B), SMB/HTTP headers, NIC/OS buffers, and disk I/O.")
    print()
    # Reference wavelength check for 5G bands (c = 3e8 m/s)
    c = 3.0e8
    print("=== TASK A3.3: REFERENCE 5G / WI-FI WAVELENGTHS (lambda = c / f) ===")
    for label, freq_hz in [("Wi-Fi 2.4 GHz", 2.4e9), ("5G Sub-6 / Wi-Fi 5 GHz", 3.5e9), ("Wi-Fi 5 GHz", 5.0e9), ("5G mmWave 28 GHz", 28.0e9)]:
        wl_cm = (c / freq_hz) * 100.0
        print(f"{label:<25}: f = {freq_hz/1e9:>4.1f} GHz -> lambda = {wl_cm:.2f} cm")


if __name__ == "__main__":
    main()

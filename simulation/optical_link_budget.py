import numpy as np
import matplotlib.pyplot as plt

# =========================================================================
# Project: Optical Fibre Link Power Budget & Attenuation Analysis Simulator
# Domain: Rail & Metro Optical Fiber Backbone (ITU-T G.652.D Single-Mode)
# =========================================================================

# Transmitter & Receiver Specifications (Typical SFP Long-Haul Transceiver)
P_tx_dBm = 0.0           # Transmitter launch power (0 dBm = 1 mW)
S_rx_dBm = -28.0         # Receiver sensitivity threshold (-28 dBm)

# Link Component Parameters
splice_interval_km = 2.0 # One fusion splice every 2 km drum length
splice_loss_dB = 0.05    # Loss per fusion splice (dB)
num_connectors = 4       # Patch panels at Tx, Rx, and ODFs
connector_loss_dB = 0.5  # Loss per mated connector pair (dB)
safety_margin_dB = 3.0   # Aging, temperature & future repair margin (dB)

# Fiber Attenuation Coefficients (ITU-T G.652.D SMF)
alpha_1310 = 0.35        # dB/km at 1310 nm (Second Window)
alpha_1550 = 0.22        # dB/km at 1550 nm (Third Window - Low Loss)

# Distance Sweep: 1 to 80 km Railway Corridor
distances_km = np.linspace(1, 80, 160)

def analyze_link(dist_km, alpha):
    num_splices = np.floor(dist_km / splice_interval_km)
    fiber_loss = alpha * dist_km
    splice_loss = num_splices * splice_loss_dB
    conn_loss = num_connectors * connector_loss_dB
    total_loss = fiber_loss + splice_loss + conn_loss + safety_margin_dB
    p_rx = P_tx_dBm - total_loss
    link_margin = p_rx - S_rx_dBm
    return total_loss, p_rx, link_margin

loss_1310, prx_1310, margin_1310 = analyze_link(distances_km, alpha_1310)
loss_1550, prx_1550, margin_1550 = analyze_link(distances_km, alpha_1550)

# Find Maximum Reachable Distance (where Link Margin >= 0 dB)
max_dist_1310 = distances_km[margin_1310 >= 0][-1]
max_dist_1550 = distances_km[margin_1550 >= 0][-1]

# Print Console Engineering Summary (For 40 km Reference Corridor)
ref_dist = 40.0
l13, p13, m13 = analyze_link(ref_dist, alpha_1310)
l15, p15, m15 = analyze_link(ref_dist, alpha_1550)

print("=================================================================")
print("  OPTICAL FIBRE LINK POWER BUDGET REPORT (40 km RAIL CORRIDOR)   ")
print("=================================================================")
print(f"Tx Power: {P_tx_dBm:.1f} dBm | Rx Sensitivity: {S_rx_dBm:.1f} dBm | Margin: {safety_margin_dB:.1f} dB")
print("-----------------------------------------------------------------")
print(f"[1310 nm Window] Total Loss: {l13:.2f} dB | Rx Power: {p13:.2f} dBm | Link Margin: {m13:.2f} dB -> {'PASS' if m13>=0 else 'FAIL'}")
print(f"[1550 nm Window] Total Loss: {l15:.2f} dB | Rx Power: {p15:.2f} dBm | Link Margin: {m15:.2f} dB -> {'PASS' if m15>=0 else 'FAIL'}")
print("-----------------------------------------------------------------")
print(f"Max Unrepeatered Reach @ 1310 nm: {max_dist_1310:.1f} km")
print(f"Max Unrepeatered Reach @ 1550 nm: {max_dist_1550:.1f} km")
print("=================================================================")

# Generate Clean 2-Panel Engineering Plot (Zero Text Overlap)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=110)
plt.subplots_adjust(wspace=0.30, top=0.84, bottom=0.16, left=0.07, right=0.97)

# Panel 1: Received Optical Power vs Distance
ax1.plot(distances_km, prx_1310, label='1310 nm (0.35 dB/km)', color='#d9534f', linewidth=2.2)
ax1.plot(distances_km, prx_1550, label='1550 nm (0.22 dB/km)', color='#0275d8', linewidth=2.2)
ax1.axhline(S_rx_dBm, color='black', linestyle='--', linewidth=1.4, label=f'Rx Sensitivity ({S_rx_dBm} dBm)')
ax1.axvline(max_dist_1310, color='#d9534f', linestyle=':', alpha=0.8)
ax1.axvline(max_dist_1550, color='#0275d8', linestyle=':', alpha=0.8)
ax1.set_title('Received Optical Power vs. Corridor Distance', fontsize=11, fontweight='bold', pad=10)
ax1.set_xlabel('Link Distance (km)', fontsize=10, fontweight='bold')
ax1.set_ylabel('Received Power, Prx (dBm)', fontsize=10, fontweight='bold')
ax1.grid(True, linestyle='--', alpha=0.5)
ax1.legend(loc='lower left', fontsize=8.5)

# Panel 2: Loss Breakdown for 40 km Corridor (1550 nm)
categories = ['Fiber Loss\n(40 km)', 'Splices\n(20 joints)', 'Connectors\n(4 pairs)', 'Safety\nMargin']
values_1550 = [
    alpha_1550 * ref_dist,
    (ref_dist / splice_interval_km) * splice_loss_dB,
    num_connectors * connector_loss_dB,
    safety_margin_dB
]
colors = ['#0275d8', '#5bc0de', '#f0ad4e', '#5cb85c']

bars = ax2.bar(categories, values_1550, color=colors, width=0.50, edgecolor='black')
ax2.set_title('1550 nm Loss Breakdown (40 km Reference Link)', fontsize=11, fontweight='bold', pad=10)
ax2.set_ylabel('Attenuation / Margin (dB)', fontsize=10, fontweight='bold')
ax2.set_ylim(0, max(values_1550) + 2.2)
ax2.tick_params(axis='x', labelsize=9)
ax2.grid(axis='y', linestyle='--', alpha=0.5)

for bar in bars:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2.0, yval + 0.25, f'{yval:.2f} dB', ha='center', va='bottom', fontweight='bold', fontsize=9)

fig.suptitle('Optical Fibre Link Power Budget & Attenuation Analysis (ITU-T G.652.D SMF)', fontsize=13, fontweight='bold')
plt.savefig('optical_link_analysis.png', dpi=300, bbox_inches='tight')
print("Saved high-res plot: optical_link_analysis.png")
plt.show()
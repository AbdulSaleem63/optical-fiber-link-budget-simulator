# Optical Fibre Link Power Budget & Attenuation Analysis Simulator

A Python-based **Telecom & Optical Fiber Network Engineering** simulation tool designed for **Rail & Metro OFC Backbone** link planning (based on **ITU-T G.652.D** Single-Mode Fiber standards). It evaluates total link attenuation, received optical power ($P_{\text{rx}}$), link margin, and maximum unrepeatered transmission distance across the **1310 nm** and **1550 nm** transmission windows.

---

## Repository Structure

```text
├── simulation/
│   └── optical_link_budget.py       # Python link budget & attenuation modeling script
├── media/
│   ├── optical_link_analysis.png    # 2-panel attenuation & power budget plot
│   └── console_report.png           # Terminal engineering summary output
└── README.md
```

---

## 1. Mathematical Model & Link Parameters
Total link loss ($L_{\text{total}}$) across a fiber corridor of length $L$ ($\text{km}$) is modeled as:

$$L_{\text{total}} = (\alpha \cdot L) + (N_s \cdot L_s) + (N_c \cdot L_c) + M_{\text{safety}}$$

$$P_{\text{rx}} = P_{\text{tx}} - L_{\text{total}}, \qquad M_{\text{link}} = P_{\text{rx}} - S_{\text{rx}}$$

| Parameter | Symbol | Configured Value | Engineering Standard / Assumption |
| :--- | :---: | :---: | :--- |
| **Transmitter Launch Power** | $P_{\text{tx}}$ | `0.0 dBm` | Long-haul SFP optical transceiver (`1 mW`) |
| **Receiver Sensitivity** | $S_{\text{rx}}$ | `-28.0 dBm` | Minimum optical power threshold for BER compliance |
| **Attenuation @ 1310 nm** | $\alpha_{1310}$ | `0.35 dB/km` | Second transmission window (zero-dispersion window) |
| **Attenuation @ 1550 nm** | $\alpha_{1550}$ | `0.22 dB/km` | Third transmission window (lowest attenuation C-band) |
| **Fusion Splice Loss** | $L_s$ | `0.05 dB/splice` | 1 splice every `2.0 km` cable drum length |
| **Connector Loss** | $L_c$ | `0.50 dB/pair` | 4 mated ODF/patch-panel connector pairs (`2.0 dB`) |
| **Aging & Repair Margin** | $M_{\text{safety}}$ | `3.0 dB` | Accounts for fiber aging, temperature, and future splices |

---

## 2. Simulation Results (40 km Reference Rail Corridor)

| Transmission Window | Fiber Loss | Splice + Connector + Margin | Total Link Loss ($L_{\text{total}}$) | Received Power ($P_{\text{rx}}$) | Link Margin ($M_{\text{link}}$) | Max Unrepeatered Reach |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1310 nm** | `14.00 dB` | `6.00 dB` | `20.00 dB` | `-20.00 dBm` | **`+8.00 dB` (PASS)** | **`61.1 km`** |
| **1550 nm** | `8.80 dB` | `6.00 dB` | `14.80 dB` | `-14.80 dBm` | **`+13.20 dB` (PASS)** | **`80.0+ km`** |

---

## 3. Visual & Console Verification

### Attenuation & Power Budget Curves
![Optical Link Analysis](media/optical_link_analysis.png)

### Console Link Budget Report
![Console Report](media/report.png)

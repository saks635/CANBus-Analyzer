# CANBus-Analyzer: AI-Driven Intrusion Detection & Physical ECU Fingerprinting

An end-to-end **Vehicular CAN Bus Analyzer and Intrusion Detection System (IDS)** combining **Arduino + MCP2515 OBD-II hardware sniffing**, **Vector DBC decoding**, **physical-layer ECU fingerprinting**, and a **PyTorch Graph Neural Network (GNN)** built on the [ECUPrint](https://github.com/LucianPopaLP/ECUPrint) dataset.

> **B.E. Stage-I Project** — Department of Electronics & Computer Engineering, SCTR's Pune Institute of Computer Technology (PICT), Pune  
> **Team:** Saksham Nilajkar, Arya Chandratreya, Soham Dawkhar | **Guide:** Mr. S. P. Dolli

---

## Key Capabilities

- **In-Vehicle Hardware Sniffing:** Arduino Uno + MCP2515 CAN controller (500 kbps, Listen-Only mode) wired to the vehicle OBD-II port (`CAN_H` Pin 6, `CAN_L` Pin 14) with USB serial capture (`arduino_serial_capture.py`).
- **ECUPrint Dataset & DBC Generation:** Structured matrix of **10 vehicles**, **54 ECUs**, and **432 CAN message streams** (`ecuprint_can_matrix.json` / `.csv`), plus auto-generated Vector `.dbc` files (`ecuprint_can_matrix/dbc_files/`).
- **CAN Bus Graph Construction:** Models the bus as a **432-node, 22,468-edge** directed weighted graph (`can_graph_data.json`) using 9 standardized physical & timing features (cycle time, frequency, clock skew, `V_mean`, `V_max`, bit time, plateau time, etc.) and inter-frame transition weights.
- **Dual-Head Graph Neural Network (GNN):** 2-layer GCN (`gnn_model.py`, 52,151 parameters) trained for 300 epochs (`train_gnn.py`) to classify frames across **54 ECU classes** and flag unrecognized IDs or anomalous frames (`ai_can_analyzer.py`).
- **Interactive Dashboard:** Single-file web dashboard (`can_analyzer_dashboard.html`) visualizing KPIs, GNN intrusion simulation, model comparisons, hardware setup, and the Stage-II roadmap.

---

## Repository Structure

```text
.
├── can_analyzer_dashboard.html           # Interactive dark-mode web dashboard
├── PROJECT_STAGE_1_REPORT.md             # Full Stage-I academic report (Markdown)
├── BE_Project_Stage_I_Report.docx        # Stage-I report (Word document)
├── CAN_Bus_Analyzer_Stage_I_Presentation.pptx
├── STAGE_1_PRESENTATION_GUIDE.txt
├── PROJECT_COMPLETE_EXPLANATION.txt      # Detailed walkthrough & verified benchmarks
├── create_docx_report.py                 # Generates the .docx report
└── ecuprint_can_matrix/
    ├── arduino_can_logger/
    │   └── arduino_can_logger.ino        # Arduino sketch for MCP2515 OBD-II capture
    ├── arduino_serial_capture.py         # USB serial logger -> CSV
    ├── mock_data/                        # Sample Arduino stream & capture summary
    ├── dbc_files/                        # 10 Vector .dbc files (one per vehicle)
    ├── ecu_print_repo/                   # ECUPrint reference docs & figures
    ├── parse_ecuprint_data.py            # Parses supplemental tables -> JSON & CSV
    ├── generate_dbc.py                   # Builds per-vehicle .dbc databases
    ├── can_stimulator.py                 # Synthetic CAN simulation & log replay
    ├── build_can_graph.py                # Builds 432-node / 22,468-edge CAN graph
    ├── gnn_model.py                      # PyTorch Dual-Head GNN architecture
    ├── train_gnn.py                      # Trains GNN & saves gnn_can_model.pt
    ├── ai_can_analyzer.py                # Real-time GNN inference & attack simulation
    ├── ecuprint_can_matrix.json / .csv   # 432-stream structured ECUPrint matrix
    ├── can_graph_data.json               # Prebuilt graph tensors & metadata
    ├── gnn_can_model.pt                  # Trained PyTorch model weights
    └── gnn_performance.png               # Training/validation loss & accuracy curves
```

> **Note on Large Raw Logs:** Multi-megabyte raw Vector CAN log dumps (`CAN_logs.zip`, `extracted_can_logs/`, and `ecuprint_can_matrix.zip`) are excluded via `.gitignore` to respect GitHub file-size and upload limits. You can download the full raw CAN logs from the upstream [ECUPrint repository](https://github.com/LucianPopaLP/ECUPrint).

---

## Quick Start

### 1. Install Dependencies

```bash
pip install torch numpy matplotlib scikit-learn pyserial
```

### 2. Run the Pipeline

All Python pipeline commands run from inside `ecuprint_can_matrix/`:

```bash
cd ecuprint_can_matrix
```

- **Parse ECUPrint matrix tables (JSON & CSV):**
  ```bash
  python parse_ecuprint_data.py
  ```
- **Generate Vector `.dbc` files for all 10 vehicles:**
  ```bash
  python generate_dbc.py
  ```
- **Run synthetic CAN bus stimulation:**
  ```bash
  python can_stimulator.py --mode synthetic --vehicle "Honda Civic" --duration 3.0
  ```
- **Build the CAN bus graph (`432` nodes, `22,468` edges):**
  ```bash
  python build_can_graph.py
  ```
- **Train the GNN model (300 epochs -> `gnn_can_model.pt` & `gnn_performance.png`):**
  ```bash
  python train_gnn.py
  ```
- **Run the AI CAN Bus Intrusion Analyzer simulation:**
  ```bash
  python ai_can_analyzer.py --vehicle "Honda Civic" --duration 3.0 --attack_prob 0.2
  ```
- **Capture live frames from Arduino + MCP2515 over USB:**
  ```bash
  python arduino_serial_capture.py --port COM3 --baud 115200
  ```

### 3. Open the Interactive Dashboard

Open `can_analyzer_dashboard.html` directly in any modern web browser.

---

## Verified GNN Benchmarks (54-Class ECU Classification)

Evaluated using `gnn_can_model.pt` on `can_graph_data.json` (stratified split, `seed=42`):

| Split | Nodes | Accuracy | Weighted F1 |
| :--- | :---: | :---: | :---: |
| **All Nodes (Overall)** | 432 | **49.77%** | 39.55% |
| Train Split (~70%) | 284 | 51.41% | 40.57% |
| Validation Split (~15%) | 63 | 47.62% | 34.88% |
| Test Split (~15%) | 85 | 45.88% | 36.03% |
| *Random Baseline (1/54)* | — | *1.85%* | — |

---

## Reference

Popa L., Groza B., Jichici C., Murvay P. S., *"ECUPrint—Physical Fingerprinting Electronic Control Units on CAN Buses Inside Cars and SAE J1939 Compliant Vehicles"*, IEEE Transactions on Information Forensics and Security, 2022.

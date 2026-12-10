# ECUPrint Dataset - CAN Bus Stimulation & Simulation Guide

This workspace contains extracted data, database definitions (`.dbc`), matrix configurations (`.json`, `.csv`), and stimulation scripts derived from the **ECUPrint Dataset** ([LucianPopaLP/ECUPrint](https://github.com/LucianPopaLP/ECUPrint)).

---

## 📊 Summary of Extracted Dataset

- **Total Vehicles Analyzed**: 10 (Honda Civic, Ford Fiesta, Ford Kuga, Ford Ecosport, Hyundai i20, Hyundai ix35, Dacia Duster, Dacia Logan, John Deere Tractor, Opel Corsa)
- **Total Identified ECUs**: 54
- **Total CAN Message Streams**: 432
- **Raw CAN Logs Included**: ~8.2+ Million CAN Frames collected via Vector CANcaseXL
- **Physical Voltage Samples**: 229,510 sampled bits captured via PicoScope 5000 Series (500 MS/s)

---

## 📁 Files & Artifacts Created

1. **`ecuprint_can_matrix.json`**: Full structured matrix containing all 432 CAN frame definitions (Vehicle, ECU, CAN ID Hex & Dec, Cycle Time ms, Frequency Hz, Clock Skew, Vmean, Vmax, Bit Time, Plateau Time).
2. **`ecuprint_can_matrix.csv`**: Flat CSV table of all 432 CAN message specs for easy import into Excel, MATLAB, or Pandas.
3. **`dbc_files/*.dbc`**: Individual Vector DBC database files for all 10 vehicles.
4. **`can_stimulator.py`**: Multi-mode Python script for synthetic CAN bus stimulation & Vector log replaying.
5. **`extracted_can_logs/`**: Extracted raw Vector CAN log files (`.txt` Vector XL format) for all 10 vehicles.

---

## 🚀 How to Run CAN Bus Stimulation

### 1. Synthetic Stimulation (Per-ECU Periodic Matrix Simulation)
Generates periodic CAN messages for all ECUs of a selected vehicle based on the ECUPrint dataset timings:

```bash
python can_stimulator.py --mode synthetic --vehicle "Honda Civic" --duration 5.0
```

Available Vehicles:
- `"Honda Civic"` (43 IDs, 6 ECUs)
- `"Ford Fiesta"` (46 IDs, 6 ECUs)
- `"Ford Kuga"` (70 IDs, 9 ECUs)
- `"Ford Ecosport"` (87 IDs, 4 ECUs)
- `"Hyundai i20"` (40 IDs, 7 ECUs)
- `"Hyundai ix35"` (26 IDs, 6 ECUs)
- `"Dacia Duster"` (12 IDs, 3 ECUs)
- `"Dacia Logan"` (46 IDs, 6 ECUs)
- `"John Deere Tractor"` (33 IDs, 3 ECUs)
- `"Opel Corsa"` (29 IDs, 4 ECUs)

### 2. Raw Vector Log Replay
Replays actual recorded CAN bus traffic logs captured from real vehicles:

```bash
python can_stimulator.py --mode replay --max_frames 50
```

Or specify a specific log file:
```bash
python can_stimulator.py --mode replay --log_file "extracted_can_logs/[ECUPrint] CAN logs/Ford Fiesta/Ford_Fiesta_20_02_2021_CANcaseXL_Static_cold_engine.txt" --max_frames 100
```

---

## 📄 Reference
Popa L., Groza B., Jichici C., Murvay P.S., *"ECUPrint—Physical Fingerprinting Electronic Control Units on CAN Buses Inside Cars and SAE J1939 Compliant Vehicles"*, IEEE Trans. Inf. Forensics Secur. 2022.

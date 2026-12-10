"""
Companion Python Script: Arduino Serial CAN Data Capture
--------------------------------------------------------
Reads raw CAN frames logged by the Arduino MCP2515 module over Serial (USB),
displays incoming packets, computes frequency/cycle time, and saves them to a CSV file.
"""

import sys
import os
import time
import csv
import argparse

try:
    import serial
    import serial.tools.list_ports
except ImportError:
    print("[ERROR] pyserial is required. Install it using: pip install pyserial")
    sys.exit(1)

def list_available_ports():
    ports = serial.tools.list_ports.comports()
    return [p.device for p in ports]

def main():
    parser = argparse.ArgumentParser(description="Capture CAN bus traffic from Arduino MCP2515")
    parser.add_argument("--port", type=str, default=None, help="Serial port (e.g. COM3, COM4)")
    parser.add_argument("--baud", type=int, default=115200, help="Serial baud rate (default: 115200)")
    parser.add_argument("--output", type=str, default="captured_live_can_traffic.csv", help="Output CSV path")
    parser.add_argument("--max_frames", type=int, default=0, help="Max frames to record (0 = unlimited)")
    args = parser.parse_args()

    port = args.port
    if not port:
        available = list_available_ports()
        if not available:
            print("[ERROR] No serial COM ports detected. Please connect your Arduino.")
            sys.exit(1)
        port = available[0]
        print(f"Auto-selected serial port: {port} (Available: {available})")

    print(f"Connecting to Arduino on {port} at {args.baud} baud...")
    try:
        ser = serial.Serial(port, args.baud, timeout=1.0)
    except Exception as e:
        print(f"[ERROR] Could not open port {port}: {e}")
        sys.exit(1)

    time.sleep(2.0) # Allow Arduino reset after serial connect

    print(f"[OK] Connected! Saving frames to: {args.output}")
    print("Press Ctrl+C to stop recording.\n")

    frame_count = 0
    with open(args.output, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp_ms", "CAN_ID_Hex", "Is_Extended", "DLC", "Data_Bytes", "Delta_ms"])

        try:
            while True:
                line = ser.readline().decode("utf-8", errors="ignore").strip()
                if not line:
                    continue

                # Filter out startup / info strings
                if line.startswith("=") or line.startswith("[") or line.startswith("List") or line.startswith("Form") or line.startswith("-"):
                    print(f"Arduino: {line}")
                    continue

                parts = [p.strip() for p in line.split(",")]
                if len(parts) >= 5:
                    writer.writerow(parts)
                    frame_count += 1
                    can_id = parts[1]
                    dlc = parts[3]
                    data = parts[4]
                    delta = parts[5] if len(parts) > 5 else "N/A"
                    print(f"[{frame_count:05d}] ID: {can_id:<8} DLC: {dlc} | Data: {data:<23} | Delta: {delta} ms")

                    if args.max_frames > 0 and frame_count >= args.max_frames:
                        print(f"\nReached max frames ({args.max_frames}). Stopping capture.")
                        break
        except KeyboardInterrupt:
            print("\nCapture stopped by user.")

    ser.close()
    print(f"\nSaved {frame_count} CAN frames to {args.output}.")

if __name__ == "__main__":
    main()

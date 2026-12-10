import json
import time
import sys
import os
import argparse
import random
import re

def load_matrix():
    with open('ecuprint_can_matrix.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def run_synthetic_simulation(vehicle_name, duration_sec=10, fps_limit=100):
    matrix = load_matrix()
    vehicle_msgs = [m for m in matrix if m['vehicle'].lower() == vehicle_name.lower()]
    
    if not vehicle_msgs:
        print(f"Vehicle '{vehicle_name}' not found. Available vehicles:")
        vehicles = sorted(list(set(m['vehicle'] for m in matrix)))
        for v in vehicles:
            print(f" - {v}")
        return

    print(f"\n=======================================================")
    print(f" STARTING CAN STIMULATION FOR VEHICLE: {vehicle_name}")
    print(f" Total Identified ECUs: {len(set(m['ecu'] for m in vehicle_msgs))}")
    print(f" Total Identified Message IDs: {len(vehicle_msgs)}")
    print(f" Duration: {duration_sec}s")
    print(f"=======================================================\n")
    print(f"{'Time (s)':<10} | {'CAN ID (Hex)':<12} | {'ECU':<8} | {'Cycle (ms)':<10} | {'DLC':<4} | {'Payload (Hex)':<18}")
    print("-" * 75)

    start_time = time.time()
    last_sent = {m['can_id_hex']: 0 for m in vehicle_msgs}
    msg_counter = {m['can_id_hex']: 0 for m in vehicle_msgs}

    total_frames = 0
    while time.time() - start_time < duration_sec:
        now = time.time()
        elapsed_ms = (now - start_time) * 1000.0

        for m in vehicle_msgs:
            cid = m['can_id_hex']
            cycle = m['cycle_time_ms']

            if elapsed_ms - last_sent[cid] >= cycle:
                last_sent[cid] = elapsed_ms
                msg_counter[cid] = (msg_counter[cid] + 1) % 256
                
                # Synthetic payload generation with rolling counter & dynamic sensor noise
                counter_byte = msg_counter[cid]
                b1 = random.randint(0, 255)
                b2 = random.randint(0, 255)
                payload = f"{counter_byte:02X}{b1:02X}{b2:02X}0000000000"[:16]
                
                curr_s = now - start_time
                print(f"{curr_s:10.4f} | {cid:<12} | {m['ecu']:<8} | {cycle:<10.1f} | {8:<4} | {payload}")
                total_frames += 1

                if fps_limit > 0:
                    time.sleep(1.0 / fps_limit)

    print(f"\nSimulation complete. Total CAN frames stimulated: {total_frames}\n")

def run_log_replay(log_filepath, max_frames=50, fast=True):
    if not os.path.exists(log_filepath):
        print(f"Log file not found: {log_filepath}")
        return

    print(f"\n=======================================================")
    print(f" REPLAYING VECTOR CAN LOG: {os.path.basename(log_filepath)}")
    print(f" Fast Mode: {fast} | Max frames: {max_frames}")
    print(f"=======================================================\n")
    print(f"{'Frame #':<8} | {'Timestamp (us)':<18} | {'CAN ID (Hex)':<12} | {'DLC':<4} | {'Data Payload':<20} | {'TID':<4}")
    print("-" * 75)

    rx_pattern = re.compile(r"RX_MSG c=(\d+), t=(\d+), id=([0-9A-Fa-f]+) l=(\d+), ([0-9A-Fa-f]+) tid=([0-9A-Fa-f]+)")

    count = 0
    with open(log_filepath, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            match = rx_pattern.search(line)
            if not match:
                continue

            channel, t_us, id_hex, dlc, data_hex, tid = match.groups()

            count += 1
            print(f"{count:<8} | {t_us:<18} | 0x{id_hex:<10} | {dlc:<4} | {data_hex:<20} | {tid}")

            if not fast:
                time.sleep(0.005)

            if max_frames > 0 and count >= max_frames:
                break

    print(f"\nReplay completed. Total frames replayed: {count}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ECUPrint CAN Bus Stimulator & Simulator")
    parser.add_argument("--vehicle", type=str, default="Honda Civic", help="Vehicle name for synthetic stimulation")
    parser.add_argument("--mode", type=str, choices=["synthetic", "replay"], default="synthetic", help="Simulation mode")
    parser.add_argument("--duration", type=float, default=3.0, help="Duration in seconds for synthetic mode")
    parser.add_argument("--log_file", type=str, default="", help="Path to Vector CAN log file for replay mode")
    parser.add_argument("--max_frames", type=int, default=30, help="Max frames to display/replay")
    
    args = parser.parse_args()

    if args.mode == "synthetic":
        run_synthetic_simulation(args.vehicle, duration_sec=args.duration)
    elif args.mode == "replay":
        if not args.log_file:
            log_dir = os.path.join("extracted_can_logs", "[ECUPrint] CAN logs")
            for root, dirs, files in os.walk(log_dir):
                for file in files:
                    if file.endswith('.txt'):
                        args.log_file = os.path.join(root, file)
                        break
                if args.log_file:
                    break
        run_log_replay(args.log_file, max_frames=args.max_frames)

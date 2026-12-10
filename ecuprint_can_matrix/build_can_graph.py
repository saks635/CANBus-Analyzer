import json
import os
import re
import numpy as np
from collections import defaultdict

def build_dataset_graphs():
    print("Loading ECUPrint matrix data...")
    with open('ecuprint_can_matrix.json', 'r', encoding='utf-8') as f:
        matrix = json.load(f)

    # 1. Unique Vehicle List
    vehicles = sorted(list(set(m['vehicle'] for m in matrix)))
    veh_to_idx = {v: i for i, v in enumerate(vehicles)}

    # 2. ECU mapping scoped per vehicle: "Vehicle_ECU"
    ecu_set = sorted(list(set(f"{m['vehicle']}_{m['ecu']}" for m in matrix)))
    ecu_to_idx = {ecu_name: idx for idx, ecu_name in enumerate(ecu_set)}
    print(f"Total identified Vehicles: {len(vehicles)} | Total ECU classes: {len(ecu_to_idx)}")

    # Extract node features & labels
    raw_feats = []
    node_labels = []
    node_metadata = []

    for item in matrix:
        v_idx = veh_to_idx[item['vehicle']]
        raw_feats.append([
            v_idx,
            item['cycle_time_ms'],
            item['frequency_hz'],
            item['clock_skew'],
            item['v_mean'],
            item['v_max'],
            item['t_bit_us'],
            item['t_plat_us'],
            8.0 # DLC
        ])
        ecu_key = f"{item['vehicle']}_{item['ecu']}"
        node_labels.append(ecu_to_idx[ecu_key])
        node_metadata.append({
            "can_id_hex": item['can_id_hex'],
            "vehicle": item['vehicle'],
            "ecu": item['ecu'],
            "label": ecu_to_idx[ecu_key]
        })

    raw_feats = np.array(raw_feats, dtype=np.float32)

    # Feature normalization per column except vehicle_idx
    mean = np.mean(raw_feats[:, 1:], axis=0)
    std = np.std(raw_feats[:, 1:], axis=0) + 1e-6
    norm_feats = np.hstack([raw_feats[:, :1], (raw_feats[:, 1:] - mean) / std])

    # Build intra-vehicle transition graph topology
    # Connect CAN IDs belonging to the SAME vehicle with edge weights based on cycle time compatibility
    transitions = defaultdict(float)
    can_id_map = {(m['vehicle'], m['can_id_hex'].upper()): i for i, m in enumerate(matrix)}

    log_dir = os.path.join("extracted_can_logs", "[ECUPrint] CAN logs")
    rx_pattern = re.compile(r"RX_MSG c=\d+, t=\d+, id=([0-9A-Fa-f]+)")

    print("Extracting transition graph edges from raw CAN logs...")
    log_files_count = 0
    for root, dirs, files in os.walk(log_dir):
        for f in files:
            if f.endswith('.txt'):
                log_files_count += 1
                vehicle_name = None
                for v in vehicles:
                    if v.lower() in root.lower() or v.lower() in f.lower():
                        vehicle_name = v
                        break
                
                if not vehicle_name:
                    continue

                filepath = os.path.join(root, f)
                prev_idx = None
                
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as fp:
                    for line_idx, line in enumerate(fp):
                        if line_idx > 100000:
                            break
                        match = rx_pattern.search(line)
                        if match:
                            hex_id = f"0X{match.group(1).upper()}"
                            key = (vehicle_name, hex_id)
                            if key in can_id_map:
                                curr_idx = can_id_map[key]
                                if prev_idx is not None and prev_idx != curr_idx:
                                    transitions[(prev_idx, curr_idx)] += 1.0
                                prev_idx = curr_idx

    print(f"Processed {log_files_count} log files. Total empirical transitions: {len(transitions)}")

    # Add intra-vehicle fully connected topology (with cycle distance similarity)
    vehicle_groups = defaultdict(list)
    for i, m in enumerate(matrix):
        vehicle_groups[m['vehicle']].append(i)

    for vname, node_indices in vehicle_groups.items():
        for u in node_indices:
            for v in node_indices:
                if u != v:
                    if (u, v) not in transitions:
                        # cycle ratio similarity weight
                        c_u = matrix[u]['cycle_time_ms']
                        c_v = matrix[v]['cycle_time_ms']
                        sim = 1.0 / (1.0 + abs(c_u - c_v) / 100.0)
                        transitions[(u, v)] = sim

    src_nodes = []
    dst_nodes = []
    weights = []

    for (u, v), w in transitions.items():
        src_nodes.append(u)
        dst_nodes.append(v)
        weights.append(float(w))

    edge_index = np.array([src_nodes, dst_nodes], dtype=np.int64)
    edge_weights = np.array(weights, dtype=np.float32)

    # Max-normalize weights
    if len(edge_weights) > 0:
        edge_weights = edge_weights / np.max(edge_weights)

    graph_data = {
        "x": norm_feats.tolist(),
        "y": node_labels,
        "edge_index": edge_index.tolist(),
        "edge_weight": edge_weights.tolist(),
        "num_nodes": len(norm_feats),
        "num_features": norm_feats.shape[1],
        "num_classes": len(ecu_to_idx),
        "ecu_map": ecu_to_idx,
        "metadata": node_metadata
    }

    with open('can_graph_data.json', 'w', encoding='utf-8') as f:
        json.dump(graph_data, f, indent=2)

    print(f"Graph dataset successfully built: {len(norm_feats)} nodes, {edge_index.shape[1]} directed edges, {len(ecu_to_idx)} ECU classes.")

if __name__ == "__main__":
    build_dataset_graphs()

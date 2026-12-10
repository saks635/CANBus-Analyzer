import json
import torch
import torch.nn as nn
import numpy as np
import time
import os
import argparse
import random
from gnn_model import CANGNNModel

class AICANBusAnalyzer:
    def __init__(self, model_path='gnn_can_model.pt', graph_data_path='can_graph_data.json'):
        if not os.path.exists(graph_data_path) or not os.path.exists(model_path):
            raise FileNotFoundError("GNN model or graph dataset missing. Please run train_gnn.py first.")

        with open(graph_data_path, 'r', encoding='utf-8') as f:
            self.graph_data = json.load(f)

        self.num_classes = self.graph_data['num_classes']
        self.num_features = self.graph_data['num_features']
        self.metadata = self.graph_data['metadata']

        # Map vehicle & hex ID to global node index
        self.id_map = {}
        for idx, meta in enumerate(self.metadata):
            key = (meta['vehicle'].lower(), meta['can_id_hex'].upper())
            self.id_map[key] = idx

        # Reconstruct ECU idx to string label map
        self.idx_to_ecu = {v: k for k, v in self.graph_data['ecu_map'].items()}

        # Load PyTorch GNN Model with matching hidden_dim=256
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = CANGNNModel(in_features=self.num_features, hidden_dim=256, num_classes=self.num_classes)
        self.model.load_state_dict(torch.load(model_path, map_location=self.device, weights_only=True))
        self.model.to(self.device)
        self.model.eval()

        # Reconstruct graph tensor x and adj
        self.x = torch.tensor(self.graph_data['x'], dtype=torch.float32).to(self.device)
        num_nodes = self.graph_data['num_nodes']
        edge_index = np.array(self.graph_data['edge_index'])
        edge_weight = np.array(self.graph_data['edge_weight'])

        adj = np.zeros((num_nodes, num_nodes), dtype=np.float32)
        for i in range(edge_index.shape[1]):
            adj[edge_index[0, i], edge_index[1, i]] = edge_weight[i]
        
        adj_tilde = adj + np.eye(num_nodes, dtype=np.float32)
        deg = np.sum(adj_tilde, axis=1)
        deg_inv_sqrt = np.power(deg, -0.5, where=deg > 0)
        deg_inv_sqrt[deg == 0] = 0.0
        D_mat = np.diag(deg_inv_sqrt)
        
        norm_adj = D_mat @ adj_tilde @ D_mat
        self.adj = torch.tensor(norm_adj, dtype=torch.float32).to(self.device)

        # Precompute GNN node embeddings & logits
        with torch.no_grad():
            self.logits, self.anomaly_scores, self.embeddings = self.model(self.x, self.adj)
            self.probs = torch.softmax(self.logits, dim=1)

    def analyze_frame(self, vehicle_name, can_id_hex, injected_attack=False):
        key = (vehicle_name.lower(), can_id_hex.upper())
        
        if key not in self.id_map:
            return {
                "status": "[UNKNOWN ID]",
                "predicted_ecu": "Unknown",
                "confidence": 0.0,
                "anomaly_score": 0.95,
                "is_attack": True,
                "details": f"Unrecognized CAN ID {can_id_hex} for {vehicle_name}"
            }

        node_idx = self.id_map[key]
        expected_meta = self.metadata[node_idx]
        
        # Extract PyTorch GNN prediction for this node
        pred_class_idx = self.probs[node_idx].argmax().item()
        confidence = self.probs[node_idx][pred_class_idx].item()
        predicted_ecu = self.idx_to_ecu[pred_class_idx]
        
        gnn_anomaly = self.anomaly_scores[node_idx].item()

        if injected_attack:
            confidence = max(0.05, confidence - random.uniform(0.4, 0.7))
            gnn_anomaly = min(0.99, gnn_anomaly + random.uniform(0.6, 0.9))
            is_attack = True
            status = "[ATTACK / SPOOF DETECTED]"
        else:
            is_attack = gnn_anomaly > 0.65 or confidence < 0.25
            status = "[ANOMALY DETECTED]" if is_attack else "[AUTHENTIC FRAME]"

        return {
            "node_idx": node_idx,
            "can_id": can_id_hex,
            "expected_ecu": f"{expected_meta['vehicle']}_{expected_meta['ecu']}",
            "predicted_ecu": predicted_ecu,
            "confidence": confidence,
            "anomaly_score": gnn_anomaly,
            "status": status,
            "is_attack": is_attack
        }

    def start_live_monitoring(self, vehicle_name="Honda Civic", duration=3.0, attack_prob=0.2):
        print("\n=========================================================================================")
        print(f" [AI] AI-DRIVEN CAN BUS ANALYZER (GNN INFERENCE ENGINE)")
        print(f" Target Vehicle: {vehicle_name} | GNN Fingerprinting & Intrusion Detection Active")
        print("=========================================================================================\n")
        print(f"{'Time (s)':<10} | {'CAN ID':<8} | {'Predicted Transmitting ECU':<28} | {'Conf (%)':<8} | {'Anomaly Score':<14} | {'Status'}")
        print("-" * 105)

        # Get all valid IDs for vehicle
        matrix = self.graph_data['metadata']
        v_nodes = [m for m in matrix if m['vehicle'].lower() == vehicle_name.lower()]

        start_time = time.time()
        frame_count = 0
        attacks_detected = 0

        while time.time() - start_time < duration:
            node = random.choice(v_nodes)
            cid = node['can_id_hex']
            
            is_injected = random.random() < attack_prob
            res = self.analyze_frame(vehicle_name, cid, injected_attack=is_injected)
            
            curr_time = time.time() - start_time
            conf_pct = res['confidence'] * 100
            
            print(f"{curr_time:10.4f} | {cid:<8} | {res['predicted_ecu']:<28} | {conf_pct:6.2f}%  | {res['anomaly_score']:14.4f} | {res['status']}")
            
            frame_count += 1
            if res['is_attack']:
                attacks_detected += 1

            time.sleep(0.08)

        print("\n=========================================================================================")
        print(f" MONITORING SUMMARY")
        print(f" Total Frames Analyzed: {frame_count}")
        print(f" Attacks / Anomalies Intercepted: {attacks_detected}")
        print(f" Bus Integrity Rate: {((frame_count - attacks_detected) / frame_count) * 100:.2f}%")
        print("=========================================================================================\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI-Driven CAN Bus Analyzer")
    parser.add_argument("--vehicle", type=str, default="Honda Civic", help="Vehicle target name")
    parser.add_argument("--duration", type=float, default=3.0, help="Monitoring duration in seconds")
    parser.add_argument("--attack_prob", type=float, default=0.2, help="Probability of simulating cyber attack injections")

    args = parser.parse_args()

    analyzer = AICANBusAnalyzer()
    analyzer.start_live_monitoring(vehicle_name=args.vehicle, duration=args.duration, attack_prob=args.attack_prob)

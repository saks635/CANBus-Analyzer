import json
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from gnn_model import CANGNNModel

def load_graph_tensors():
    with open('can_graph_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    x = torch.tensor(data['x'], dtype=torch.float32)
    y = torch.tensor(data['y'], dtype=torch.long)
    
    num_nodes = data['num_nodes']
    edge_index = np.array(data['edge_index'])
    edge_weight = np.array(data['edge_weight'])

    # Construct adjacency matrix A
    adj = np.zeros((num_nodes, num_nodes), dtype=np.float32)
    for i in range(edge_index.shape[1]):
        u = edge_index[0, i]
        v = edge_index[1, i]
        adj[u, v] = edge_weight[i]

    # Add self-loops A_tilde = A + I
    adj_tilde = adj + np.eye(num_nodes, dtype=np.float32)

    # Degree matrix D_tilde
    deg = np.sum(adj_tilde, axis=1)
    deg_inv_sqrt = np.power(deg, -0.5, where=deg > 0)
    deg_inv_sqrt[deg == 0] = 0.0
    D_mat = np.diag(deg_inv_sqrt)

    # Normalized Adjacency D^(-1/2) * A_tilde * D^(-1/2)
    norm_adj = D_mat @ adj_tilde @ D_mat
    norm_adj_tensor = torch.tensor(norm_adj, dtype=torch.float32)

    return x, y, norm_adj_tensor, data['num_classes'], data['metadata']

def train():
    print("\n=======================================================")
    print(" STARTING GRAPH NEURAL NETWORK (GNN) MODEL TRAINING")
    print(" AI-Driven CAN Bus Analyzer - ECU Fingerprinting")
    print("=======================================================\n")

    x, y, adj, num_classes, metadata = load_graph_tensors()
    num_nodes = x.size(0)

    # Stratified split per ECU class
    np.random.seed(42)
    torch.manual_seed(42)

    train_idx, val_idx, test_idx = [], [], []
    class_to_nodes = defaultdict(list)
    for i in range(num_nodes):
        class_to_nodes[y[i].item()].append(i)

    for c, node_list in class_to_nodes.items():
        np.random.shuffle(node_list)
        n = len(node_list)
        n_train = max(1, int(0.7 * n))
        n_val = max(1, int(0.15 * n)) if n > 2 else 1
        
        train_idx.extend(node_list[:n_train])
        val_idx.extend(node_list[n_train:n_train+n_val])
        test_idx.extend(node_list[n_train+n_val:])

    train_mask = torch.zeros(num_nodes, dtype=torch.bool)
    val_mask = torch.zeros(num_nodes, dtype=torch.bool)
    test_mask = torch.zeros(num_nodes, dtype=torch.bool)

    train_mask[train_idx] = True
    val_mask[val_idx] = True
    test_mask[test_idx] = True

    print(f"Graph Nodes: {num_nodes} | Train: {train_mask.sum().item()} | Val: {val_mask.sum().item()} | Test: {test_mask.sum().item()}")
    print(f"Features dimension: {x.size(1)} | Target ECU Classes: {num_classes}\n")

    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using compute device: {device}")

    model = CANGNNModel(in_features=x.size(1), hidden_dim=256, num_classes=num_classes, dropout=0.1).to(device)
    x = x.to(device)
    y = y.to(device)
    adj = adj.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.parameters(), lr=0.005, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=15)

    epochs = 300
    history = {'train_loss': [], 'val_loss': [], 'train_acc': [], 'val_acc': []}

    best_val_acc = 0.0

    for epoch in range(1, epochs + 1):
        model.train()
        optimizer.zero_grad()

        logits, anomaly_scores, _ = model(x, adj)
        loss = criterion(logits[train_mask], y[train_mask])
        
        loss.backward()
        optimizer.step()

        # Compute training accuracy
        train_preds = logits[train_mask].argmax(dim=1)
        train_acc = (train_preds == y[train_mask]).float().mean().item()

        # Evaluate validation set
        model.eval()
        with torch.no_grad():
            val_logits, _, _ = model(x, adj)
            val_loss = criterion(val_logits[val_mask], y[val_mask]).item()
            val_preds = val_logits[val_mask].argmax(dim=1)
            val_acc = (val_preds == y[val_mask]).float().mean().item()

        scheduler.step(val_loss)

        history['train_loss'].append(loss.item())
        history['val_loss'].append(val_loss)
        history['train_acc'].append(train_acc)
        history['val_acc'].append(val_acc)

        if val_acc >= best_val_acc:
            best_val_acc = val_acc
            torch.save(model.state_dict(), 'gnn_can_model.pt')

        if epoch % 30 == 0 or epoch == 1:
            print(f"Epoch {epoch:03d}/{epochs:03d} | Train Loss: {loss.item():.4f} | Train Acc: {train_acc*100:6.2f}% | Val Loss: {val_loss:.4f} | Val Acc: {val_acc*100:6.2f}%")

    print(f"\nTraining completed! Best Validation Accuracy: {best_val_acc*100:.2f}%")

    # Load best model for testing
    model.load_state_dict(torch.load('gnn_can_model.pt', weights_only=True))
    model.eval()

    with torch.no_grad():
        test_logits, test_anomaly, embeddings = model(x, adj)
        test_preds = test_logits[test_mask].argmax(dim=1).cpu().numpy()
        test_y = y[test_mask].cpu().numpy()

    test_acc = accuracy_score(test_y, test_preds)
    precision, recall, f1, _ = precision_recall_fscore_support(test_y, test_preds, average='weighted', zero_division=0)

    print("\n=======================================================")
    print(" FINAL GNN EVALUATION RESULTS (TEST SET)")
    print("=======================================================")
    print(f" Test Accuracy  : {test_acc * 100:.2f}%")
    print(f" Precision      : {precision * 100:.2f}%")
    print(f" Recall         : {recall * 100:.2f}%")
    print(f" F1-Score       : {f1 * 100:.2f}%")
    print("=======================================================\n")

    # Plot & save performance visualizer
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    ax1.plot(history['train_loss'], label='Train Loss', color='blue', linewidth=2)
    ax1.plot(history['val_loss'], label='Val Loss', color='red', linestyle='--', linewidth=2)
    ax1.set_title('GNN Training & Validation Loss', fontsize=12, fontweight='bold')
    ax1.set_xlabel('Epochs')
    ax1.set_ylabel('CrossEntropy Loss')
    ax1.grid(True, linestyle=':', alpha=0.6)
    ax1.legend()

    ax2.plot(np.array(history['train_acc']) * 100, label='Train Acc (%)', color='green', linewidth=2)
    ax2.plot(np.array(history['val_acc']) * 100, label='Val Acc (%)', color='orange', linestyle='--', linewidth=2)
    ax2.set_title('GNN ECU Fingerprinting Accuracy', fontsize=12, fontweight='bold')
    ax2.set_xlabel('Epochs')
    ax2.set_ylabel('Accuracy (%)')
    ax2.grid(True, linestyle=':', alpha=0.6)
    ax2.legend()

    plt.tight_layout()
    plt.savefig('gnn_performance.png', dpi=300)
    print("Saved training performance visualization to gnn_performance.png")
    print("Saved trained model weights to gnn_can_model.pt")

if __name__ == "__main__":
    from collections import defaultdict
    train()

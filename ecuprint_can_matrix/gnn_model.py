import torch
import torch.nn as nn
import torch.nn.functional as F

class GraphConvLayer(nn.Module):
    """
    Graph Convolutional Layer: H^(l+1) = sigma( D^(-1/2) A D^(-1/2) H^(l) W^(l) )
    Supports weighted directed adjacency matrices.
    """
    def __init__(self, in_features, out_features):
        super(GraphConvLayer, self).__init__()
        self.linear = nn.Linear(in_features, out_features, bias=False)
        self.bias = nn.Parameter(torch.zeros(out_features))

    def forward(self, x, adj):
        # x: [N, in_features]
        # adj: [N, N] normalized adjacency matrix
        support = self.linear(x) # [N, out_features]
        output = torch.matmul(adj, support) + self.bias # [N, out_features]
        return output

class GraphAttentionLayer(nn.Module):
    """
    Graph Attention Layer (GAT): Computes attention weights between connected nodes.
    """
    def __init__(self, in_features, out_features, dropout=0.2, alpha=0.2):
        super(GraphAttentionLayer, self).__init__()
        self.in_features = in_features
        self.out_features = out_features
        self.dropout = dropout
        self.alpha = alpha

        self.W = nn.Parameter(torch.empty(size=(in_features, out_features)))
        nn.init.xavier_uniform_(self.W.data, gain=1.414)
        self.a = nn.Parameter(torch.empty(size=(2 * out_features, 1)))
        nn.init.xavier_uniform_(self.a.data, gain=1.414)

        self.leakyrelu = nn.LeakyReLU(self.alpha)

    def forward(self, h, adj):
        # h: [N, in_features]
        # adj: [N, N]
        Wh = torch.mm(h, self.W) # [N, out_features]
        N = Wh.size(0)

        a_input = torch.cat([Wh.repeat(1, N).view(N * N, -1), Wh.repeat(N, 1)], dim=1).view(N, N, 2 * self.out_features)
        e = self.leakyrelu(torch.matmul(a_input, self.a).squeeze(2)) # [N, N]

        zero_vec = -9e15 * torch.ones_like(e)
        attention = torch.where(adj > 0, e, zero_vec)
        attention = F.softmax(attention, dim=1)
        attention = F.dropout(attention, self.dropout, training=self.training)
        
        h_prime = torch.matmul(attention, Wh)
        return h_prime

class CANGNNModel(nn.Module):
    """
    Graph Neural Network for AI-Driven CAN Bus Analyzer
    Perform ECU Physical Fingerprinting & Anomaly Detection
    """
    def __init__(self, in_features=8, hidden_dim=128, num_classes=54, dropout=0.2, use_gat=False):
        super(CANGNNModel, self).__init__()
        self.use_gat = use_gat
        
        if use_gat:
            self.layer1 = GraphAttentionLayer(in_features, hidden_dim, dropout=dropout)
            self.layer2 = GraphAttentionLayer(hidden_dim, hidden_dim // 2, dropout=dropout)
        else:
            self.layer1 = GraphConvLayer(in_features, hidden_dim)
            self.layer2 = GraphConvLayer(hidden_dim, hidden_dim // 2)

        self.bn1 = nn.BatchNorm1d(hidden_dim)
        self.bn2 = nn.BatchNorm1d(hidden_dim // 2)
        self.dropout = nn.Dropout(dropout)

        # ECU Classification Head
        self.classifier = nn.Sequential(
            nn.Linear(hidden_dim // 2, 64),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(64, num_classes)
        )

        # Anomaly Detection Head (Predicts anomaly score [0, 1])
        self.anomaly_detector = nn.Sequential(
            nn.Linear(hidden_dim // 2, 32),
            nn.ReLU(),
            nn.Linear(32, 1),
            nn.Sigmoid()
        )

    def forward(self, x, adj):
        # Layer 1
        h = self.layer1(x, adj)
        h = self.bn1(h)
        h = F.relu(h)
        h = self.dropout(h)

        # Layer 2
        h = self.layer2(h, adj)
        h = self.bn2(h)
        h = F.relu(h)
        embeddings = self.dropout(h)

        # Multi-task predictions
        ecu_logits = self.classifier(embeddings)
        anomaly_scores = self.anomaly_detector(embeddings)

        return ecu_logits, anomaly_scores, embeddings

if __name__ == "__main__":
    print("Testing CANGNNModel architecture...")
    model = CANGNNModel(in_features=8, hidden_dim=128, num_classes=54)
    x = torch.randn(100, 8)
    adj = torch.eye(100)
    logits, anomaly, emb = model(x, adj)
    print("Logits shape:", logits.shape)
    print("Anomaly shape:", anomaly.shape)
    print("Embeddings shape:", emb.shape)
    print("Model architecture verification successful!")

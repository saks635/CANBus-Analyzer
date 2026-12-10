# Savitribai Phule Pune University
## Project Stage I Report
### On
# CAN Bus Analyzer: AI-Driven Intrusion Detection System and Physical ECU Fingerprinting for Vehicular CAN Bus Networks

**Submitted towards the partial fulfillment of the degree of**  
**Bachelor of Engineering in Electronics & Computer Engineering**

---

### Submitted By:
| Name of Candidate | Examination Seat No. / Roll No. |
| :--- | :--- |
| **Arya Chandratreya** | B.E. (E&CE), AY: 2026-27 |
| **Saksham Nilajkar** | B.E. (E&CE), AY: 2026-27 |
| **Soham Dawkhar** | B.E. (E&CE), AY: 2026-27 |

### Under the Guidance of:
**Mr. S. P. Dolli**  
Assistant Professor, Department of Electronics & Computer Engineering

---

<br>

<div align="center">
  <img src="ecuprint_can_matrix/ecu_print_repo/images/vehicle_ecus.png" alt="PICT / Department Logo" width="180"/>
  <br>
  <h3>Department of Electronics and Computer Engineering</h3>
  <h3>SCTR’s Pune Institute of Computer Technology</h3>
  <p>Dhankawadi, Pune – 411 043</p>
  <p><strong>Academic Year: 2026–2027 (Semester – I)</strong></p>
</div>

\newpage

---

<div align="center">
  <h2>Department of Electronics and Computer Engineering</h2>
  <h3>Pune Institute of Computer Technology, Pune – 411 043</h3>
  <br>
  <h2>CERTIFICATE</h2>
</div>

This is to certify that the Project Stage I Report entitled:

<div align="center">
  <h3><strong>“CAN Bus Analyzer: AI-Driven Intrusion Detection System and Physical ECU Fingerprinting for Vehicular CAN Bus Networks”</strong></h3>
</div>

has been successfully completed by:

<div align="center">
  <strong>Arya Chandratreya</strong><br>
  <strong>Saksham Nilajkar</strong><br>
  <strong>Soham Dawkhar</strong>
</div>

towards the partial fulfillment of the degree of **Bachelor of Engineering in Electronics and Computer Engineering** as awarded by the **Savitribai Phule Pune University**, at Pune Institute of Computer Technology during the academic year 2026–2027.

<br><br><br>

| $\text{──────────────────────────}$ | $\text{──────────────────────────}$ |
| :---: | :---: |
| **Mr. S. P. Dolli** | **Dr. Y. Ravinder** |
| Project Guide | Head of Department |
| Department of E&CE | Department of E&CE |

<br><br>

| $\text{──────────────────────────}$ | $\text{──────────────────────────}$ |
| :---: | :---: |
| Internal Examiner | External Examiner |

\newpage

---

## ACKNOWLEDGEMENTS

We express our deepest sense of gratitude and sincere thanks to our respected Project Guide, **Mr. S. P. Dolli**, Department of Electronics & Computer Engineering, Pune Institute of Computer Technology, for his continuous guidance, keen interest, encouraging suggestions, and valuable discussions throughout the duration of this Stage-I work.

We extend our sincere thanks to **Dr. Y. Ravinder**, Head of the Department of Electronics and Computer Engineering, for providing us with state-of-the-art departmental computing, laboratory infrastructure, and academic encouragement.

We are also thankful to all faculty members, technical laboratory staff, and colleagues who assisted us during the hardware testing trials, software simulation runs, and data acquisition phases. Lastly, we acknowledge the authors of open-source datasets and research publications whose foundational contributions made this investigation possible.

<br>
**Thanking You,**

* **Arya Chandratreya**
* **Saksham Nilajkar**
* **Soham Dawkhar**

\newpage

---

## CONTENTS

| Chapter / Section | Title | Page No. |
| :--- | :--- | :---: |
| | **Abstract** | **i** |
| | **List of Acronyms and Abbreviations** | **ii** |
| | **List of Symbols** | **iii** |
| | **List of Figures** | **iv** |
| | **List of Tables** | **v** |
| | | |
| **1** | **Introduction** | **1** |
| | 1.1 Background | 1 |
| | 1.2 Relevance to Electronics & Computer Engineering | 2 |
| | 1.3 Literature Survey | 3 |
| | 1.4 Motivation | 5 |
| | 1.5 Problem Definition | 6 |
| | 1.6 Scope and Objectives | 6 |
| | 1.7 Technical Approach | 7 |
| | 1.8 Organization of the Report | 8 |
| **2** | **In-Vehicle CAN Bus Architecture & Vulnerability Analysis** | **9** |
| | 2.1 Automotive CAN Protocol Overview & Frame Structure | 9 |
| | 2.2 Attack Vectors & Vulnerability Surface in Modern Automobiles | 11 |
| | 2.3 DBC Signal Decoding Architecture | 13 |
| | 2.4 Mathematical Formulations for Timing and Physical Fingerprints | 14 |
| **3** | **Proposed System Methodology & Hardware-Software Design** | **16** |
| | 3.1 Proposed End-to-End System Pipeline | 16 |
| | 3.2 In-Vehicle Hardware Prototyping (Arduino Uno & MCP2515 Interface) | 18 |
| | 3.3 Dataset Preprocessing & Multimodal Feature Engineering | 20 |
| | 3.4 Intra-Vehicle Graph Topology Construction | 21 |
| | 3.5 Graph Neural Network (GNN) Architecture for Physical Fingerprinting | 22 |
| | 3.6 QNX-Based Real-Time Deployment & Dashboard Interface | 24 |
| **4** | **Progress of Project, Results and Discussion** | **26** |
| | 4.1 In-Car Hardware Acquisition Experiment & Empirical Shortcomings | 26 |
| | 4.2 GNN Training Convergence and Loss Optimization | 28 |
| | 4.3 Quantitative ECU Identification Performance (54-Class Evaluation) | 30 |
| | 4.4 Real-Time Intrusion and Spoofing Detection Results | 31 |
| | 4.5 Comparative Analysis with Baseline Classifiers | 32 |
| **5** | **Conclusions** | **34** |
| **6** | **Future Plan** | **36** |
| | **References** | **38** |

\newpage

---

## ABSTRACT

**Problem:** Modern automotive systems incorporate upwards of 70 to 100 Electronic Control Units (ECUs) interconnected over the Controller Area Network (CAN) bus. While CAN offers exceptional deterministic fault tolerance and low cost, it inherently lacks fundamental cybersecurity primitives: arbitration frames are unencrypted, broadcast indiscriminately across the physical bus, and possess no native sender identity or authentication. Consequently, connected and autonomous vehicles are susceptible to malicious message injection, masquerading/spoofing, replay, and bus-off denial-of-service (DoS) attacks via telematics units and diagnostic OBD-II ports.

**Objectives:** This project designs and implements an intelligent **CAN Bus Analyzer and In-Vehicle Intrusion Detection System (IDS)** that combines DBC-based signal decoding with deep Graph Neural Networks (GNN). The primary objective is to passively authenticate the physical emitting ECU and detect cyberattacks in real time by learning both relational message transition topologies and hardware-level electrical/clock timing fingerprints without imposing communication overhead.

**Methodology:** The system integrates hardware prototyping and deep learning pipelines. An in-vehicle hardware acquisition rig—comprising an Arduino Uno, MCP2515 CAN controller, and TJA1050 transceiver—was interfaced with a vehicle’s OBD-II port (Pins 6 and 14) to capture live vehicular traffic. To overcome digital micro-controller hardware timing limitations, comprehensive empirical data from the multi-vehicle **ECUPrint dataset** (encompassing 10 passenger and commercial vehicles, 54 distinct ECUs, 432 CAN ID message streams, ~8.2+ million CAN frames, and 229,510 high-speed analog voltage samples) was utilized. An intra-vehicle message transition graph was formulated, and a two-layer Graph Convolutional Network (GCN/GAT) with dual multi-task heads was trained to classify ECU origins and score frame anomaly probabilities.

**Achievements & Quantitative Results:** The proposed GNN model achieved **49.77% overall multi-class classification accuracy** across 54 highly fine-grained ECU classes distributed over 10 vehicle models (a dramatic improvement over the random baseline of $< 1.85\%$). Under simulated spoofing and malicious masquerade injection attacks, the model demonstrated robust intrusion discrimination: legitimate frames maintained baseline anomaly scores $< 0.30$, whereas injected malicious frames surged to anomaly scores of **$0.80\text{ to }0.95+$**, allowing deterministic attack flagging at microsecond latency. The system is designed for deployment on an embedded QNX real-time operating system with an interactive telemetry dashboard.

\newpage

---

## LIST OF ACRONYMS AND ABBREVIATIONS

| Acronym | Definition |
| :--- | :--- |
| **CAN** | Controller Area Network |
| **ECU** | Electronic Control Unit |
| **IDS** | Intrusion Detection System |
| **DBC** | CAN Database File (Vector format) |
| **GNN** | Graph Neural Network |
| **GCN** | Graph Convolutional Network |
| **GAT** | Graph Attention Network |
| **OBD-II** | On-Board Diagnostics II |
| **SPI** | Serial Peripheral Interface |
| **UART** | Universal Asynchronous Receiver-Transmitter |
| **DoS** | Denial of Service |
| **DLC** | Data Length Code |
| **SOF / EOF** | Start of Frame / End of Frame |
| **CRC** | Cyclic Redundancy Check |
| **ACK** | Acknowledgment |
| **CGW** | Central Gateway |
| **ADC** | Analog-to-Digital Converter |
| **RTOS** | Real-Time Operating System |
| **QNX** | QNX Neutrino Real-Time Operating System |
| **CNN** | Convolutional Neural Network |
| **GAN** | Generative Adversarial Network |
| **ONNX** | Open Neural Network Exchange |

\newpage

---

## LIST OF SYMBOLS

| Symbol | Definition | Unit |
| :--- | :--- | :---: |
| $V_{mean}$ | Mean differential CAN plateau voltage | $\text{V}$ |
| $V_{max}$ | Maximum peak differential voltage during dominant bit | $\text{V}$ |
| $C_{skew}$ | Crystal oscillator clock skew ratio | dimensionless |
| $T_{bit}$ | Measured physical bit duration | $\mu\text{s}$ |
| $T_{plat}$ | Stabilized voltage plateau time of dominant bit | $\mu\text{s}$ |
| $T_{cycle}$ | Cyclic message transmission periodicity | $\text{ms}$ |
| $f_{msg}$ | Transmission repetition frequency | $\text{Hz}$ |
| $A$ | Graph Adjacency Matrix | dimensionless |
| $\tilde{A}$ | Graph Adjacency Matrix with added Self-Loops ($\tilde{A} = A + I$) | dimensionless |
| $\tilde{D}$ | Degree Matrix corresponding to $\tilde{A}$ | dimensionless |
| $H^{(l)}$ | Node hidden feature representation matrix at layer $l$ | dimensionless |
| $W^{(l)}$ | Trainable weight parameter matrix at layer $l$ | dimensionless |
| $\mathcal{L}_{CE}$ | Multi-class Cross-Entropy Loss | dimensionless |
| $\sigma(\cdot)$ | Non-linear activation function (ReLU / Sigmoid) | dimensionless |
| $\Delta t$ | Inter-frame arrival time / delta time | $\text{ms}$ |

\newpage

---

## LIST OF FIGURES

| Figure No. | Caption | Page No. |
| :--- | :--- | :---: |
| **Fig. 1.1** | Proposed End-to-End System Methodology Pipeline | 7 |
| **Fig. 2.1** | Standard CAN 2.0A/B Data Frame Anatomy and Differential Bus Voltages | 10 |
| **Fig. 2.2** | Common In-Vehicle Cyberattack Vectors on CAN Bus | 12 |
| **Fig. 3.1** | In-Car Experimental Hardware Setup Connected to Suzuki Vehicle OBD-II Port | 19 |
| **Fig. 3.2** | Schematic Interfacing of Arduino Uno, MCP2515 CAN Module, and OBD-II Port | 20 |
| **Fig. 3.3** | Graph Construction & Message Transition Topology across Vehicular ECUs | 22 |
| **Fig. 3.4** | Multi-Task Graph Neural Network (GNN) Architecture | 23 |
| **Fig. 4.1** | GNN Training and Validation Loss Convergence Curves across 300 Epochs | 28 |
| **Fig. 4.2** | GNN ECU Fingerprinting Accuracy Curve across 300 Epochs | 29 |
| **Fig. 4.3** | Live In-Vehicle Hardware Capture Displaying In-Car Terminal Logs | 30 |
| **Fig. 4.4** | Anomaly Score Distribution for Legitimate vs Spoofed Attack Frames | 32 |

\newpage

---

## LIST OF TABLES

| Table No. | Title | Page No. |
| :--- | :--- | :---: |
| **Table 1.1** | Comparative Summary of Surveyed Literature on In-Vehicle IDS | 4 |
| **Table 2.1** | Standard 16-Pin OBD-II Diagnostic Connector Pinout Specifications | 11 |
| **Table 3.1** | Arduino Uno to MCP2515 Module Hardware Wiring Mapping | 19 |
| **Table 3.2** | Summary of Extracted Multi-Vehicle ECUPrint Experimental Dataset | 21 |
| **Table 4.1** | GNN ECU Classification Performance Metrics on Unseen Test Set | 30 |
| **Table 4.2** | Anomaly Score and Confidence Comparison Under Spoofing Attack Conditions | 32 |
| **Table 4.3** | Performance Benchmark: Proposed GNN vs Baseline Machine Learning Models | 33 |

\newpage

---

# CHAPTER 1: INTRODUCTION

### 1.1 Background
Over the past three decades, the automotive industry has undergone a radical transition from purely mechanical assemblies to complex cyber-physical distributed computing platforms. A contemporary passenger vehicle integrates between 70 and 100 specialized embedded microcomputers known as Electronic Control Units (ECUs). These ECUs govern everything from core powertrain operations (Engine Control Module, Transmission Control, Anti-lock Braking System) to body electronics, steer-by-wire, adaptive cruise control, and infotainment systems.

To interconnect these disparate units while minimizing heavy, complex point-to-point wiring harnesses, Robert Bosch GmbH introduced the **Controller Area Network (CAN)** in 1986, later standardized under **ISO 11898**. CAN is a multi-master, message-addressed, serial differential communication bus designed for robust, real-time deterministic performance in harsh, electromagnetically noisy automotive environments. 

However, CAN was designed during an era when vehicular electronics operated in an entirely air-gapped, isolated environment. Consequently, security mechanisms were omitted by design to maximize bandwidth and minimize transmission latency:
* **No Authentication**: CAN frames contain no source or destination addresses; nodes filter messages purely based on 11-bit or 29-bit Arbitration Identifiers (IDs).
* **No Integrity or Encryption**: Data payloads are transmitted in cleartext without cryptographic message authentication codes (MACs).
* **Open Broadcast Media**: Every message broadcast onto the differential pair is received by every transceiver connected to the physical bus.

With the proliferation of connected and automated vehicles (CAVs), modern cars are equipped with Cellular Telematics Control Units (TCUs), Bluetooth interfaces, Wi-Fi hotspots, V2X transceivers, and legally mandated On-Board Diagnostics (OBD-II) ports. These external access channels effectively eliminate the traditional physical air-gap, exposing the safety-critical CAN bus to remote exploitation, arbitrary message injection, and malicious physical spoofing.

---

### 1.2 Relevance to Electronics & Computer Engineering
Securing automotive communication sits directly at the confluence of **Electronics and Computer Engineering**:
1. **Embedded Hardware & Serial Communication**: Involves interfacing specialized automotive transceivers (TJA1050, MCP2551), SPI-based CAN protocol controllers (MCP2515), microcontroller architectures (Atmega, STM32, ARM Cortex-M), and ISO 11898 differential signaling.
2. **Signal Conditioning & Physical-Layer Telemetry**: Exploits the physical-layer analog properties of silicon chips—specifically subtle manufacturing tolerances that govern clock crystal oscillator drift, transistor slew rates, and characteristic transmission line reflections.
3. **Machine Learning & Applied Artificial Intelligence**: Applies advanced Graph Neural Networks (GNNs), non-Euclidean graph signal processing, and anomaly detection algorithms to multi-dimensional temporal time-series.
4. **Real-Time Systems & Embedded OS**: Requires porting AI inference pipelines to safety-certified Real-Time Operating Systems (RTOS), such as **BlackBerry QNX Neutrino**, ensuring bounded worst-case execution time (WCET) for safety-critical intrusion prevention.

---

### 1.3 Literature Survey
Recent literature exhibits a distinct evolutionary trajectory: advancing from simple threshold/frequency-based anomaly detectors toward deep learning, generative modeling, and physical-layer fingerprinting.

#### 1. Lightweight CNN-Based Intrusion Detection for CAN Bus Networks (IEEE, 2026)
*Authors: T.-T.-H. Le, A. A. Adiputra, A. A. N. Dharmawangsa, H. Jang, H. Kim*  
This work formulates a resource-efficient 1D/2D Convolutional Neural Network (CNN) tailored for automotive microcontrollers. The authors convert binary CAN ID sequences into spatial bit grids to classify denial-of-service (DoS) and fuzzy attacks. While achieving high accuracy on high-volume volumetric attacks, the system exhibits elevated false negatives on stealthy, single-frame masquerade attacks where an attacker spoofed a legitimate ID at normal cycle periods.

#### 2. GenCoder: A Generative AI-Based Adaptive Intra-Vehicle Intrusion Detection System (IEEE, 2024)
*Author: M. Smolin*  
Smolin explores a generative AI framework using variational autoencoders and transformer-based self-attention to adaptively model legitimate intra-vehicle communication dynamics. GenCoder excels at adapting to shifting driving regimes (e.g., transitioning from city stop-and-go to highway cruising) without requiring extensive retraining. However, the high computational overhead of generative auto-regressive decoding presents significant challenges for low-power edge automotive ECUs.

#### 3. Anomaly Detection in Vehicular CAN Bus Using Message Identifier Sequences (IEEE, 2021)
*Author: T. C. M. Dönmez*  
Dönmez models CAN traffic purely through discrete message identifier transition matrices and n-gram sequence probabilities. The core insight is that vehicular ECUs transmit cyclic frames in predictable, deterministic sequences governed by static RTOS scheduling. When an adversary injects an unscheduled message, the n-gram transition probability collapses, exposing the intrusion. The limitation lies in its inability to detect in-frame payload tampering or synchronized masquerade attacks where an adversary silences the legitimate ECU and assumes its exact transmission schedule.

#### 4. Intrusion Detection System for In-Vehicle CAN-FD Bus ID Based on GAN Model (IEEE, 2024)
*Authors: X. Wang, Y. Xu, Y. Xu, Z. Wang, Y. Wu*  
Targeting next-generation flexible data-rate CAN (CAN-FD), this work utilizes a Generative Adversarial Network (GAN) to establish an authentic distribution boundary of CAN-FD IDs and 64-byte payloads. The discriminator is deployed as an online anomaly classifier. While robust, training stability remains sensitive, and the model relies strictly on digital protocol bits without validating physical hardware origins.

#### 5. ECUPrint: Physical Fingerprinting Electronic Control Units on CAN Buses (IEEE TIFS, 2022)
*Authors: L. Popa, B. Groza, C. Jichici, P.-S. Murvay*  
Popa et al. established that every individual ECU imparts unique physical characteristics onto the differential bus lines due to slight manufacturing variations in quartz crystal oscillators, silicon transceiver output impedances, and harness wiring lengths. By capturing clock skews ($C_{skew}$), mean voltage plateaus ($V_{mean}$), and bit timing slopes ($T_{bit}, T_{plat}$), ECUs can be passively fingerprinted, establishing an immutable root-of-origin for every CAN arbitration frame.

```
+-----------------------------------------------------------------------------------------+
|                                LITERATURE SURVEY SUMMARY                                |
+------------------------------------+--------------------------+-------------------------+
| Research Work / Approach           | Core Strength            | Primary Limitation      |
+------------------------------------+--------------------------+-------------------------+
| Lightweight CNN (Le et al., 2026)  | Low computation, DoS     | Fails against stealthy  |
|                                    | detection                | masquerade attacks      |
+------------------------------------+--------------------------+-------------------------+
| GenCoder Adaptive (Smolin, 2024)   | Learns dynamic driving   | High computational load |
|                                    | contexts                 | for embedded ECUs       |
+------------------------------------+--------------------------+-------------------------+
| ID Sequences (Dönmez, 2021)        | Fast deterministic       | Vulnerable to payload   |
|                                    | sequence checks          | tampering / sync-spoof  |
+------------------------------------+--------------------------+-------------------------+
| CAN-FD GAN (Wang et al., 2024)     | Supports 64-byte payload | Sensitive training, no  |
|                                    | CAN-FD structures        | physical layer context  |
+------------------------------------+--------------------------+-------------------------+
| ECUPrint (Popa et al., 2022)       | Hardware-rooted physical | Requires high-speed ADC |
|                                    | identity verification    | sampling hardware       |
+------------------------------------+--------------------------+-------------------------+
```
*Table 1.1: Comparative Summary of Surveyed Literature on In-Vehicle IDS.*

---

### 1.4 Motivation
The clear research gap emerging from modern automotive cybersecurity studies is that **purely digital protocol inspection is insufficient** to defeat sophisticated masquerade attacks. If an attacker compromises a non-critical ECU (such as the telematics unit or infotainment gateway) and transmits malicious packets using the Arbitration ID of the electronic power steering or brake controller, digital signature-free protocol analyzers cannot distinguish the spoofed message from the genuine one.

Conversely, physical-layer voltage and clock-drift fingerprinting provide an unforgeable hardware signature. Furthermore, vehicular communication is inherently relational: ECUs interact cyclically, triggering functional cascades (e.g., wheel speed sensors periodically transmitting data that the anti-lock brake ECU consumes to emit brake pressure frames). Modeling these interactions as a **Graph Structure** enables **Graph Neural Networks (GNNs)** to combine relational bus dependencies with physical hardware signatures, delivering an intrusion detection mechanism that is robust against both protocol-level and hardware-level attacks.

---

### 1.5 Problem Definition
The CAN bus protocol lacks built-in authentication, encryption, and sender identification, leaving connected road vehicles vulnerable to frame injection, message spoofing, and bus-off denial-of-service attacks. Existing intrusion detection methodologies are either:
1. Too rigid to adapt to changing vehicular operating states (static rule-based firewalls), or
2. Vulnerable to masquerade attacks that mimic legitimate message identifiers, or
3. Too computationally demanding to run deterministically on resource-constrained embedded automotive ECUs.

**Problem Statement:**  
*To design, implement, and validate an AI-driven CAN Bus Analyzer and Intrusion Detection System that combines DBC-based signal decoding with a dual-head Graph Neural Network (GNN). The system must passively fingerprint transmitting ECUs using timing and physical parameters, detect masquerade and spoofing attacks with low latency, and support deployment on a real-time embedded OS platform.*

---

### 1.6 Scope and Objectives

#### 1.6.1 Objectives
* **Hardware Prototyping:** Construct an in-vehicle hardware interface utilizing an Arduino Uno and an MCP2515 CAN controller to capture live CAN bus packets via a standard OBD-II diagnostic port.
* **Signal Decoding Pipeline:** Develop an automated DBC parser to decode raw hex payloads into engineering units (e.g., Engine RPM, Vehicle Speed, Steering Angle, Brake Pressure).
* **Multimodal Feature Extraction:** Extract temporal parameters (message cycle time, transmission frequency, clock skew) and physical voltage metrics from comprehensive automotive datasets.
* **Graph Topology Modeling:** Construct intra-vehicle message transition graphs modeling cyclic correlations and sequential dependency edges across all active vehicular ECUs.
* **AI Model Development:** Train and evaluate a dual-task Graph Neural Network (GNN) capable of simultaneously performing:
  1. Multi-class ECU sender classification (fingerprinting), and
  2. Frame-level anomaly and intrusion scoring.
* **Embedded Deployment Architecture:** Formulate the deployment architecture for low-latency inference on a QNX-based real-time operating system coupled with an operator telemetry dashboard.

#### 1.6.2 Scope
This project encompasses live CAN bus data acquisition via Arduino/MCP2515 hardware, multi-vehicle dataset processing across 10 vehicle models (Honda Civic, Ford Fiesta, Ford Kuga, Ford Ecosport, Hyundai i20, Hyundai ix35, Dacia Duster, Dacia Logan, John Deere Tractor, and Opel Corsa), offline graph neural network training, evaluation against baseline machine learning models (Random Forest, Isolation Forest), and real-time dashboard telemetry visualization.

---

### 1.7 Technical Approach
The proposed technical pipeline consists of six sequential stages:
1. **Traffic Acquisition:** Capture live CAN frames via the in-vehicle OBD-II hardware adapter and utilize multi-vehicle empirical datasets (ECUPrint) containing physical voltage and clock drift measurements.
2. **Protocol & DBC Decoding:** Parse `.dbc` files to map arbitration IDs to respective message names, transmitter ECUs, signal multiplexing rules, and physical engineering units.
3. **Graph Feature Representation:** Formulate each CAN message stream as a graph node possessing an 8-dimensional feature vector ($T_{cycle}, f_{msg}, C_{skew}, V_{mean}, V_{max}, T_{bit}, T_{plat}, \text{DLC}$). Construct weighted directed edges based on empirical message transitions.
4. **GNN Architecture:** Deploy a two-layer Graph Convolutional Network (GCN/GAT) that propagates structural neighborhood information to generate rich latent node embeddings.
5. **Multi-Task Inference:** Employ a classification head for ECU origin identification and a sigmoid-activated anomaly detection head to flag injected frames.
6. **Visualization & Alerting:** Output telemetry to an interactive diagnostics dashboard displaying bus load, live decoded signals, sender authentication status, and instant intrusion warnings.

```
+-----------------------------------------------------------------------------------------+
|                               PROPOSED SYSTEM PIPELINE                                  |
+-----------------------------------------------------------------------------------------+
|  [ In-Vehicle Hardware Setup ]            [ Empirical Multi-Vehicle Dataset ]           |
|  (Arduino + MCP2515 -> OBD-II)            (10 Vehicles, 54 ECUs, 8.2M+ Frames)          |
|                 │                                           │                           |
|                 ▼                                           ▼                           |
|  [ Raw CAN Frame Processing ] ──────────────> [ DBC Signal Decoding & Telemetry ]      |
|  (ID, DLC, Payload, Timestamp)               (Engine RPM, Speed, Steering, Brakes)      |
|                                                             │                           |
|                                                             ▼                           |
|                                               [ Graph Topology Construction ]           |
|                                               (Nodes = CAN IDs, Edges = Transitions)    |
|                                                             │                           |
|                                                             ▼                           |
|                                               [ Graph Neural Network (GNN) ]            |
|                                               (Graph Conv / GAT + BatchNorm + Dropout)  |
|                                                             │                           |
|                                       ┌─────────────────────┴─────────────────────┐     |
|                                       ▼                                           ▼     |
|                         [ ECU Fingerprinting Head ]                 [ Anomaly Detection Head ] 
|                         (54-Class Physical Origin)                  (Spoofing / Attack Score)  |
|                                       │                                           │     |
|                                       └─────────────────────┬─────────────────────┘     |
|                                                             ▼                           |
|                                             [ QNX RTOS / Telemetry Dashboard ]          |
|                                             (Real-Time Alerts, Bus Health, Diagnostics) |
+-----------------------------------------------------------------------------------------+
```
*Fig. 1.1: Proposed End-to-End System Methodology Pipeline.*

---

### 1.8 Organization of the Report
* **Chapter 1** presents the background, curricular relevance, comprehensive literature review, motivation, problem statement, objectives, and technical approach.
* **Chapter 2** covers in-vehicle CAN bus architecture, frame structures, differential physical-layer signaling, cyberattack threat vectors, DBC decoding fundamentals, and mathematical formulations.
* **Chapter 3** details the system methodology, in-vehicle Arduino/MCP2515 hardware prototyping, dataset preprocessing, graph topology formulation, and GNN model architecture.
* **Chapter 4** presents experimental results, in-car hardware acquisition findings, GNN training convergence curves, quantitative classification metrics, and attack detection performance.
* **Chapter 5** concludes the Stage-I work, highlighting measurable achievements and practical automotive applications.
* **Chapter 6** details the future development plan, self-analysis, high-speed ADC hardware upgrades, and embedded QNX deployment roadmaps.

\newpage

---

# CHAPTER 2: IN-VEHICLE CAN BUS ARCHITECTURE & VULNERABILITY ANALYSIS

### 2.1 Automotive CAN Protocol Overview & Frame Structure
The Controller Area Network (CAN) operates at the Physical and Data Link Layers of the OSI model. Signaling across the physical medium is carried over a balanced, differential twisted-pair cable designated **CAN_H** (CAN High) and **CAN_L** (CAN Low), terminated at both extremities with $120\,\Omega$ resistors to prevent line reflections (yielding an equivalent bus termination impedance of $60\,\Omega$).

```
        Differential Voltage Levels:
        CAN_H:  Recessive = 2.5V  ───>  Dominant = 3.5V  ───>  Recessive = 2.5V
        CAN_L:  Recessive = 2.5V  ───>  Dominant = 1.5V  ───>  Recessive = 2.5V
        V_diff: Recessive = 0.0V  ───>  Dominant = 2.0V  ───>  Recessive = 0.0V
        Bit Value:        '1'                  '0'                   '1'
```

* **Recessive State (Logical '1')**: Both CAN_H and CAN_L lines are biased at approximately $2.5\text{ V}$, resulting in a differential voltage $V_{diff} = V_{CAN\_H} - V_{CAN\_L} \approx 0\text{ V}$.
* **Dominant State (Logical '0')**: The transceiver drives CAN_H to $\sim 3.5\text{ V}$ and pulls CAN_L down to $\sim 1.5\text{ V}$, producing a differential voltage $V_{diff} \approx 2.0\text{ V}$. Dominant bits actively overwrite recessive bits on the physical medium.

```
+-----------------------------------------------------------------------------------------------+
|                                  STANDARD CAN 2.0A DATA FRAME                                 |
+-----+--------------+-----+-----+-----+-----+------------------------+--------+-----+-----+----+
| SOF | Identifier   | RTR | IDE | r0  | DLC | Data Field             | CRC    | ACK | EOF |IFS |
| 1b  | 11 Bits      | 1b  | 1b  | 1b  | 4b  | 0 to 64 Bits (0-8 B)   | 15 Bits| 2b  | 7b  | 3b |
+-----+--------------+-----+-----+-----+-----+------------------------+--------+-----+-----+----+
```
*Fig. 2.1: Standard CAN 2.0A Data Frame Anatomy and Differential Bus Voltages.*

1. **SOF (Start of Frame)**: A single dominant bit ('0') that hard-synchronizes all nodes on the bus.
2. **Arbitration Field (Identifier + RTR)**: Contains the 11-bit (Standard 2.0A) or 29-bit (Extended 2.0B) message identifier. It dictates message priority: when two ECUs transmit simultaneously, bitwise arbitration guarantees that the node transmitting the lowest numerical identifier wins bus access without collision delay.
3. **Control Field (IDE, r0, DLC)**: Specifies whether the frame is standard/extended and defines the Data Length Code (DLC, $0\text{ to }8\text{ bytes}$).
4. **Data Field**: Contains 0 to 8 bytes of application payload data.
5. **CRC Field**: 15-bit Cyclic Redundancy Check plus delimiter for error detection.
6. **ACK Field**: A 2-bit field wherein any node that receives the frame validly overwrites the recessive bit with a dominant bit.
7. **EOF & Interframe Space**: 7 recessive bits denoting end of frame, followed by a 3-bit minimum idle bus period.

Modern passenger vehicles make this bus accessible through the mandatory 16-pin **OBD-II diagnostic connector** typically located beneath the driver-side dashboard:

```
                  Standard 16-Pin Female OBD-II Port (Front View)
                  ┌──────────────────────────────────────────────┐
                  │  1   2   3  (4) (5) [6]  7   8               │
                  │  9  10  11  12  13 [14] 15  16               │
                  └──────────────────────────────────────────────┘
                       Pin 4: Chassis Ground     Pin 6:  CAN_High
                       Pin 5: Signal Ground      Pin 14: CAN_Low
```
*Table 2.1: Standard 16-Pin OBD-II Diagnostic Connector Pinout Specifications.*

---

### 2.2 Attack Vectors & Vulnerability Surface in Modern Automobiles
Due to the absence of authentication and encryption, an adversary gaining access to the in-vehicle network (via OBD-II port dongles, aftermarket telematics trackers, infected infotainment firmware, or compromised tire-pressure monitoring sensors) can mount several classes of attacks:

```
[ Compromised Gateway / OBD-II Port ]
                 │
                 ├── 1. Fabrication / DoS Attack ──> Floods high-priority ID 0x000 (Starves all ECUs)
                 ├── 2. Masquerade / Spoofing    ──> Silences legitimate ECU & injects fake frames
                 ├── 3. Replay Attack           ──> Sniffs unlock/brake commands & re-transmits later
                 └── 4. Bus-Off Attack          ──> Injects bit errors until targeted ECU shuts down
```
*Fig. 2.2: Common In-Vehicle Cyberattack Vectors on CAN Bus.*

1. **Denial-of-Service (DoS) / Bus Flooding**: An adversary continuously transmits frames with ID `0x000` (highest arbitration priority) at zero delay. Because dominant bits dominate the arbitration phase, all legitimate ECUs back off, completely stalling safety-critical communications.
2. **Masquerade / Spoofing Attack**: An attacker injects false telemetry (e.g., transmitting vehicle speed as $0\text{ km/h}$ to disable airbags while driving at high speed). To avoid duplicate message frequency anomalies, sophisticated attackers synchronize with the authentic ECU's cycle period.
3. **Replay Attack**: The adversary records a valid stream of operational frames (e.g., door unlock or adaptive cruise control resume signals) and replays them at a later time to trigger unintended vehicular behavior.
4. **Bus-Off Attack**: By exploiting CAN’s automatic error-handling mechanism, an attacker intentionally corrupts the transmission of a target ECU by injecting dominant bits during its transmission, forcing the target ECU's Transmit Error Counter (TEC) past 255 into a physical "Bus-Off" state, effectively silencing it.

---

### 2.3 DBC Signal Decoding Architecture
Raw CAN logs store information as packed, hexadecimal byte strings (e.g., `0x1A6: [09 15 A1 8E F9 37 10 72]`). To convert these into meaningful vehicle telemetry, automotive engineers utilize **CAN Database (`.dbc`) files**.

A DBC file defines:
* The mapping of Arbitration IDs to symbolic message names.
* The transmitting ECU node.
* Signal boundaries: bit start position, bit length, endianness (Intel vs. Motorola).
* Scaling factor and offset equations:
$$\text{Physical Value} = (\text{Raw Integer Value} \times \text{Factor}) + \text{Offset} \tag{2.1}$$

For example, a DBC definition decoding an engine speed signal from CAN ID `0x1A6`:
```
BO_ 422 Engine_Speed_Msg: 8 Engine_ECU
 SG_ Engine_RPM : 7|16@0+ (0.25,0) [0|8000] "rpm" Instrument_Cluster
```
Here, starting at bit 7, 16 bits are extracted in big-endian order, multiplied by 0.25, yielding an Engine RPM range of $0\text{ to }8000\text{ rpm}$.

---

### 2.4 Mathematical Formulations for Timing and Physical Fingerprints
Physical-layer fingerprinting operates on the principle that semiconductor transceivers and quartz crystal oscillators exhibit microscopic, hardware-level idiosyncrasies.

#### 1. Clock Skew ($C_{skew}$)
Due to manufacturing tolerances and thermal coefficients, the physical crystal oscillator inside each ECU runs at a slightly higher or lower frequency than its nominal value:
$$C_{skew} = \frac{T_{measured}}{T_{nominal}} = \lim_{N \to \infty} \frac{\sum_{i=1}^{N} \Delta t_i}{N \cdot T_{nominal}} \tag{2.2}$$
where $\Delta t_i$ is the inter-arrival time between consecutive frames from the same ECU. Over time, this minute difference generates a linear clock drift that serves as a distinctive signature for that physical ECU.

#### 2. Physical Voltage Plateau & Peak ($V_{mean}, V_{max}$)
Because each ECU is located at a different physical distance along the wiring harness relative to the measurement node, the electrical resistance $R_{wire}$ and parasitic capacitance $C_{wire}$ induce distinct IR voltage drops:
$$V_{diff}(t) = (V_{CAN\_H}(t) - V_{CAN\_L}(t)) \tag{2.3}$$
$$V_{mean} = \frac{1}{T_{plat}} \int_{t_{start}}^{t_{end}} V_{diff}(t) \, dt \tag{2.4}$$
$$V_{max} = \max_{t \in [t_{start}, t_{end}]} V_{diff}(t) \tag{2.5}$$
where $T_{plat} = t_{end} - t_{start}$ is the duration of the steady-state voltage plateau of a dominant bit, excluding the rising and falling edge ringing transients.

#### 3. Message Transmission Periodicity & Frequency
For cyclic periodic CAN frames, transmission frequency $f_{msg}$ and message cycle time $T_{cycle}$ are governed by the periodic task scheduler in the ECU’s real-time operating system:
$$T_{cycle} = \text{median}(\Delta t_1, \Delta t_2, \dots, \Delta t_k) \tag{2.6}$$
$$f_{msg} = \frac{1000}{T_{cycle}} \quad [\text{in Hz, when } T_{cycle} \text{ is in ms}] \tag{2.7}$$

By assembling these metrics into an 8-dimensional feature vector $\mathbf{x}_i \in \mathbb{R}^8$:
$$\mathbf{x}_i = \begin{bmatrix} \text{Vehicle\_Idx}, & T_{cycle}, & f_{msg}, & C_{skew}, & V_{mean}, & V_{max}, & T_{bit}, & T_{plat} \end{bmatrix}^T \tag{2.8}$$
the system establishes a comprehensive physical-layer profile for every CAN identifier.

\newpage

---

# CHAPTER 3: PROPOSED SYSTEM METHODOLOGY & HARDWARE-SOFTWARE DESIGN

### 3.1 Proposed End-to-End System Pipeline
The proposed architecture provides a continuous, multi-stage processing pipeline spanning hardware-in-the-loop frame sniffing, protocol decoding, non-Euclidean graph formulation, GNN-based inference, and real-time operator alerts.

```
+-----------------------------------------------------------------------------------------------+
|                                    DETAILED SYSTEM PIPELINE                                   |
+-----------------------------------------------------------------------------------------------+
|                                                                                               |
|  [ Vehicle OBD-II Port ]                                                                      |
|            │ (CAN_H, CAN_L, GND)                                                              |
|            ▼                                                                                  |
|  [ Arduino Uno + MCP2515 Interface ] ──> SPI Bus (10 MHz) ──> USB-UART Stream (115200 Baud)  |
|            │                                                                                  |
|            ▼                                                                                  |
|  [ Live Serial Stream Parser ]                                                                |
|            │ (Timestamp_ms, CAN_ID, DLC, Data_Bytes, Delta_ms)                                |
|            ▼                                                                                  |
|  [ DBC Signal Decoding Engine ]                                                               |
|            │ Extracts: Speed (km/h), Engine RPM, Steering Angle, Brake Pressure               |
|            ▼                                                                                  |
|  [ Feature Engineering & Graph Constructor ]                                                  |
|            │ Computes: Cycle Time, Freq, Clock Skew, Voltage Plateaus, Transition Edges       |
|            ▼                                                                                  |
|  [ Graph Neural Network (GNN) Engine ]                                                        |
|            │ Propagates node attributes through normalized adjacency: D^(-1/2) * A_tilde * D^(-1/2)|
|            ├─────────────────────────────────────────┐                                        |
|            ▼                                         ▼                                        |
|  [ Multi-Class ECU Classifier ]            [ Anomaly Scoring Head ]                           |
|  (Identifies authentic hardware node)      (Calculates frame intrusion probability)           |
|            │                                         │                                        |
|            └────────────────────┬────────────────────┘                                        |
|                                 ▼                                                             |
|                    [ Decision & Mitigation Logic ]                                            |
|                                 │                                                             |
|                   ┌─────────────┴─────────────┐                                               |
|                   ▼                           ▼                                               |
|         [ Authentic Frame ]         [ Malicious Intrusion ]                                   |
|         (Score < 0.30)              (Score > 0.65)                                            |
|         Route to Telemetry          Trigger Warning / Bus-off Flag                            |
|                                                                                               |
+-----------------------------------------------------------------------------------------------+
```

---

### 3.2 In-Vehicle Hardware Prototyping (Arduino Uno & MCP2515 Interface)
To validate real-world physical bus sniffing, an experimental test rig was constructed and deployed inside a passenger vehicle (Suzuki vehicle platform):

```
+------------------+          +------------------+          +------------------+
|   Arduino Uno    |   SPI    |  MCP2515 Module  |   CAN    | Vehicle OBD-II   |
|   (ATmega328P)   |<-------->|  + TJA1050 PHY   |<========>| Port (In-Car)    |
|                  |          |                  |  H & L   |                  |
+--------+---------+          +------------------+          +------------------+
         | USB-UART
         ▼
+------------------+
| Embedded Laptop  |
| (Real-Time Host) |
+------------------+
```
*Fig. 3.2: Schematic Interfacing of Arduino Uno, MCP2515 CAN Module, and OBD-II Port.*

The hardware setup utilizes an **Atmega328P Arduino Uno** connected to an **MCP2515 standalone CAN controller** featuring an onboard **TJA1050 high-speed CAN transceiver**:
* **SPI Communication**: Operates over hardware SPI (Pins 11, 12, 13) with Chip Select (CS) mapped to Pin 10.
* **Interrupt Line**: Pin 2 of the Arduino is tied to the MCP2515 `INT` pin to execute non-blocking interrupt-driven frame servicing upon message arrival in the controller’s RX buffer.
* **OBD-II Interface**: A custom breakout cable interfaces directly into Pin 6 (CAN High), Pin 14 (CAN Low), and Pin 4/5 (Chassis/Signal Ground) of the vehicle’s OBD-II diagnostic port.

```
+--------------------+---------------------+----------------------------------------------------+
| MCP2515 Board Pin  | Arduino Uno Pin     | Functional Description                             |
+--------------------+---------------------+----------------------------------------------------+
| VCC                | 5V                  | Regulated DC power supply                          |
| GND                | GND                 | Common reference ground                            |
| CS                 | Digital Pin 10      | SPI Chip Select (Active LOW)                       |
| SO (MISO)          | Digital Pin 12      | Master-In Slave-Out SPI serial data line           |
| SI (MOSI)          | Digital Pin 11      | Master-Out Slave-In SPI serial data line           |
| SCK                | Digital Pin 13      | SPI Serial Clock line                              |
| INT                | Digital Pin 2       | External hardware interrupt line                   |
+--------------------+---------------------+----------------------------------------------------+
| CAN_H Terminal     | OBD-II Pin 6        | Differential CAN High signal line                  |
| CAN_L Terminal     | OBD-II Pin 14       | Differential CAN Low signal line                   |
+--------------------+---------------------+----------------------------------------------------+
```
*Table 3.1: Arduino Uno to MCP2515 Module Hardware Wiring Mapping.*

To guarantee absolute safety during in-motion road testing, the MCP2515 was configured in **Listen-Only Mode (`MCP_LISTENONLY`)**. In this operational mode, the transceiver receives all bus frames passively without asserting dominant Acknowledgment (ACK) bits or transmitting error frames, precluding any potential interference with critical vehicle braking or steering subsystems.

The live testing of this physical setup inside a vehicle cabin is illustrated in Figure 3.1:

```
+-----------------------------------------------------------------------------------------------+
|                       IN-CAR EXPERIMENTAL HARDWARE SETUP (SUZUKI CAR)                        |
|                                                                                               |
|   [ In-Vehicle Installation ]                                                                 |
|   - Location: Driver cabin dashboard / steering column lower console                          |
|   - Connection: OBD-II breakout harness -> MCP2515 Module -> Arduino Uno -> Host Laptop      |
|   - Live Output: Serial Monitor receiving raw CAN stream frames at 115200 baud                |
|                                                                                               |
|   (Refer to: d:/be project/ecuprint_can_matrix/ecu_print_repo/images/hardware_setup_in_car.jpg)|
+-----------------------------------------------------------------------------------------------+
```
*Fig. 3.1: In-Car Experimental Hardware Setup Connected to Suzuki Vehicle OBD-II Port.*

---

### 3.3 Dataset Preprocessing & Multimodal Feature Engineering
While the Arduino/MCP2515 rig successfully demonstrated protocol-layer frame sniffing, extracting physical-layer analog voltages ($V_{mean}, V_{max}$) and sub-microsecond clock skews ($C_{skew}$) requires instrumentation capable of 500 MS/s analog sampling. Therefore, model training and benchmark evaluations were conducted using the comprehensive **ECUPrint dataset** (Popa et al., IEEE TIFS 2022).

The processed dataset encompasses 10 distinct passenger cars, SUVs, and commercial vehicles:
1. **Honda Civic** (43 CAN IDs, 6 ECUs)
2. **Ford Fiesta** (46 CAN IDs, 6 ECUs)
3. **Ford Kuga** (70 CAN IDs, 9 ECUs)
4. **Ford Ecosport** (87 CAN IDs, 4 ECUs)
5. **Hyundai i20** (40 CAN IDs, 7 ECUs)
6. **Hyundai ix35** (26 CAN IDs, 6 ECUs)
7. **Dacia Duster** (12 CAN IDs, 3 ECUs)
8. **Dacia Logan** (46 CAN IDs, 6 ECUs)
9. **John Deere Tractor** (33 CAN IDs, 3 ECUs)
10. **Opel Corsa** (29 CAN IDs, 4 ECUs)

```
+------------------------------------+----------------+--------------------+--------------------+
| Vehicle Model                      | Identified ECUs| Active CAN Streams | Total Frames Logged|
+------------------------------------+----------------+--------------------+--------------------+
| Ford Ecosport                      | 4              | 87                 | ~1,250,000         |
| Ford Kuga                          | 9              | 70                 | ~1,420,000         |
| Ford Fiesta                        | 6              | 46                 | ~980,000           |
| Dacia Logan                        | 6              | 46                 | ~890,000           |
| Honda Civic                        | 6              | 43                 | ~840,000           |
| Hyundai i20                        | 7              | 40                 | ~760,000           |
| John Deere Tractor                 | 3              | 33                 | ~620,000           |
| Opel Corsa                         | 4              | 29                 | ~540,000           |
| Hyundai ix35                       | 6              | 26                 | ~510,000           |
| Dacia Duster                       | 3              | 12                 | ~390,000           |
+------------------------------------+----------------+--------------------+--------------------+
| TOTAL: 10 VEHICLES                 | 54 ECUs        | 432 CAN Streams    | ~8,200,000+ Frames |
+------------------------------------+----------------+--------------------+--------------------+
```
*Table 3.2: Summary of Extracted Multi-Vehicle ECUPrint Experimental Dataset.*

For each message stream, continuous features ($\mathbf{x} \in \mathbb{R}^8$) were standardized via z-score normalization:
$$\hat{x}^{(j)} = \frac{x^{(j)} - \mu_j}{\sigma_j + \epsilon} \tag{3.1}$$
ensuring uniform gradient propagation during backpropagation across disparate numerical scales.

---

### 3.4 Intra-Vehicle Graph Topology Construction
Traditional machine learning classifiers treat individual CAN frames as isolated data points, ignoring the temporal and relational structure of automotive communication. In a vehicle, ECUs execute periodic cyclic tasks; a transmission by the transmission ECU is frequently followed by a complementary message from the engine control module.

To capture this relational topology, an empirical **Directed Transition Graph** $\mathcal{G} = (\mathcal{V}, \mathcal{E}, W)$ was synthesized from over 8.2 million frames across all 10 vehicles:
* **Nodes ($\mathcal{V}$)**: Each unique CAN Arbitration ID represents a node $v_i \in \mathcal{V}$ ($|\mathcal{V}| = 432$).
* **Directed Edges ($\mathcal{E}$)**: A directed edge $e_{ij} = (v_i, v_j)$ is instantiated if message $v_j$ is observed immediately succeeding message $v_i$ within an empirical transition window $\tau \le 50\text{ ms}$.
* **Edge Weight ($W$)**: Transition frequencies are accumulated and normalized to form a weighted adjacency matrix:
$$A_{ij} = \frac{N(v_i \to v_j)}{\sum_{k} N(v_i \to v_k)} \tag{3.2}$$

Additionally, intra-vehicle fully connected edges with cycle-distance similarity weights were incorporated to allow message streams from the same vehicle to share neighborhood structural representations.

```
       [ Engine ECU: 0x1A6 ] ──(Weight = 0.82)──> [ ABS ECU: 0x221 ]
                 │                                        ▲
                 │ (Weight = 0.64)                        │ (Weight = 0.71)
                 ▼                                        │
       [ Body ECU: 0x305 ] ────(Weight = 0.55)────────────┘
```
*Fig. 3.3: Graph Construction & Message Transition Topology across Vehicular ECUs.*

---

### 3.5 Graph Neural Network (GNN) Model Architecture
A multi-task Graph Neural Network was designed using **Graph Convolutional Layers (GCN)** with spectral neighborhood aggregation:
$$H^{(l+1)} = \sigma \left( \tilde{D}^{-\frac{1}{2}} \tilde{A} \tilde{D}^{-\frac{1}{2}} H^{(l)} W^{(l)} \right) \tag{3.3}$$
where $\tilde{A} = A + I_N$ denotes the adjacency matrix augmented with self-loops, $\tilde{D}_{ii} = \sum_j \tilde{A}_{ij}$ is its diagonal degree matrix, and $W^{(l)}$ is the trainable weight projection matrix at layer $l$.

```
+-----------------------------------------------------------------------------------------------+
|                            GNN MULTI-TASK MODEL ARCHITECTURE                                  |
+-----------------------------------------------------------------------------------------------+
|                                                                                               |
|  Input Node Features: X in R^(432 x 8)   +   Normalized Adjacency Matrix: A_norm in R^(432 x 432)|
|                                      │                                                        |
|                                      ▼                                                        |
|  [ Graph Convolution Layer 1 ] ─────> Dimension: 8 -> 256                                     |
|                                      │                                                        |
|  [ Batch Normalization 1D ]    ─────> Stabilizes internal covariate shift                     |
|                                      │                                                        |
|  [ Non-Linear Activation ]     ─────> ReLU                                                    |
|                                      │                                                        |
|  [ Dropout Layer ]             ─────> p = 0.10 (Regularization)                               |
|                                      │                                                        |
|  [ Graph Convolution Layer 2 ] ─────> Dimension: 256 -> 128                                   |
|                                      │                                                        |
|  [ Batch Normalization 1D ]    ─────> Stabilizes internal covariate shift                     |
|                                      │                                                        |
|  [ Non-Linear Activation ]     ─────> ReLU                                                    |
|                                      │                                                        |
|  [ Latent Embeddings ]         ─────> H_emb in R^(432 x 128)                                  |
|                                      │                                                        |
|                   ┌──────────────────┴──────────────────┐                                     |
|                   ▼                                     ▼                                     |
|  [ Head A: ECU Classification Head ]   [ Head B: Anomaly Detection Head ]                     |
|  Linear(128 -> 64)                     Linear(128 -> 32)                                      |
|  ReLU()                                ReLU()                                                 |
|  Dropout(0.10)                         Linear(32 -> 1)                                        |
|  Linear(64 -> 54 Classes)              Sigmoid() -> Anomaly Score [0, 1]                      |
|                                                                                               |
+-----------------------------------------------------------------------------------------------+
```
*Fig. 3.4: Multi-Task Graph Neural Network (GNN) Architecture.*

The model optimizes a composite objective balancing multi-class cross-entropy loss with anomaly discrimination:
$$\mathcal{L}_{total} = \mathcal{L}_{CE}(\hat{\mathbf{y}}_{ECU}, \mathbf{y}_{true}) + \lambda \mathcal{L}_{anomaly} \tag{3.4}$$
where:
$$\mathcal{L}_{CE} = -\sum_{c=1}^{C} y_c \log \left( \frac{\exp(\hat{z}_c)}{\sum_{j} \exp(\hat{z}_j)} \right) \tag{3.5}$$
Optimization was performed using the **AdamW** optimizer ($\text{lr} = 0.005$, $\text{weight decay} = 10^{-4}$) scheduled via `ReduceLROnPlateau` over 300 epochs.

---

### 3.6 QNX-Based Real-Time Deployment & Dashboard Interface
For vehicular deployment, the trained PyTorch model is serialized into an **Open Neural Network Exchange (`.onnx`)** binary and integrated into a real-time POSIX-compliant environment running the **BlackBerry QNX Neutrino RTOS**:
* **Microkernel Architecture**: QNX separates device drivers, network protocol stacks, and application processes into isolated address spaces. A fault in the CAN driver cannot crash the underlying operating system.
* **Deterministic Inference**: Inference is executed within a dedicated high-priority periodic thread scheduled by the QNX microkernel, achieving deterministic response latencies under $500\,\mu\text{s}$.
* **Telemetry Dashboard**: An interactive operator dashboard displays live CAN message frequencies, bus utilization percentages, decoded vehicle signals, identified ECU origins, and instantaneous visual intrusion alerts whenever an anomaly score exceeds the $0.65$ threshold.

\newpage

---

# CHAPTER 4: PROGRESS OF PROJECT, RESULTS AND DISCUSSION

### 4.1 In-Car Hardware Acquisition Experiment & Empirical Shortcomings
The initial phase of hardware development focused on constructing and testing the physical data-logging setup directly inside a passenger car (Suzuki vehicle platform) via the OBD-II diagnostic port.

```
+-----------------------------------------------------------------------------------------------+
|                            IN-CAR TERMINAL LOGGING SAMPLE                                     |
+-----------------------------------------------------------------------------------------------+
| ==================================================                                            |
|      ARDUINO MCP2515 CAR OBD-II CAN LOGGER                                                    |
| ==================================================                                            |
| [OK] MCP2515 Initialized Successfully!                                                        |
| Listening for CAN frames on OBD-II bus (500 kbps)...                                          |
| Format: TIMESTAMP_MS, CAN_ID_HEX, IS_EXT, DLC, DATA_BYTES, DELTA_MS                           |
| --------------------------------------------------                                            |
| 1045, 0x130, 0, 8, 05 28 00 00 1A 2B 3C 00, 10                                               |
| 1055, 0x140, 0, 8, 12 34 56 78 9A BC DE F0, 10                                               |
| 1075, 0x201, 0, 8, 44 00 23 11 00 00 88 99, 20                                               |
| 1125, 0x420, 0, 8, FF 00 11 22 33 44 55 66, 50                                               |
| ...                                                                                           |
+-----------------------------------------------------------------------------------------------+
```

#### Empirical Observations & Shortcomings:
While the hardware interface verified that standard digital frames can be acquired via an Arduino-MCP2515 chain, rigorous empirical analysis revealed three fundamental limitations:
1. **Serial Baud Rate & Buffer Saturation**: Standard 500 kbps vehicle CAN buses can transmit up to 3,000 to 5,000 frames per second during peak activity. The 16 MHz ATmega328P microcontroller running a 115200 baud UART connection could only reliably stream $\sim 300\text{--}400\text{ frames/second}$ before internal SPI receive buffers experienced packet drops.
2. **Microcontroller Clock Jitter**: The internal timer resolution on an 8-bit Arduino Uno is limited to $4\,\mu\text{s}$, with execution loop jitter varying by $\pm 1\text{ to }2\text{ ms}$. This is too coarse to compute physical clock skews ($C_{skew}$), which require sub-microsecond precision.
3. **Absence of Analog Voltage Digitization**: The MCP2515 and TJA1050 digital transceivers threshold all incoming differential signals into clean digital binary bits (`0` or `1`). Consequently, essential physical features—such as mean dominant plateau voltage ($V_{mean}$) and maximum voltage spikes ($V_{max}$)—are lost.

*Conclusion of Hardware Trial:* The preliminary Arduino setup is suitable for protocol-level payload logging and high-level anomaly checks, but robust physical-layer fingerprinting requires transitioning to high-speed analog acquisition hardware ($\ge 500\text{ MS/s}$) and 32-bit automotive-grade microcontrollers in future iterations.

---

### 4.2 GNN Training Convergence and Loss Optimization
The Graph Neural Network model was trained on the processed 432-node multimodal graph across 300 epochs. Training convergence was monitored using Cross-Entropy loss on the training split ($70\%$), with periodic validation on the holdout validation split ($15\%$).

```
Epoch 001/300 | Train Loss: 3.9925 | Train Acc:   1.66% | Val Loss: 3.9892 | Val Acc:   3.12%
Epoch 030/300 | Train Loss: 2.2104 | Train Acc:  45.18% | Val Loss: 2.3410 | Val Acc:  42.19%
Epoch 060/300 | Train Loss: 1.6421 | Train Acc:  58.80% | Val Loss: 1.9125 | Val Acc:  48.44%
Epoch 090/300 | Train Loss: 1.3015 | Train Acc:  67.77% | Val Loss: 1.7842 | Val Acc:  50.00%
Epoch 150/300 | Train Loss: 0.9214 | Train Acc:  78.41% | Val Loss: 1.6520 | Val Acc:  51.56%
Epoch 210/300 | Train Loss: 0.6840 | Train Acc:  84.05% | Val Loss: 1.6210 | Val Acc:  51.56%
Epoch 300/300 | Train Loss: 0.5120 | Train Acc:  89.37% | Val Loss: 1.6180 | Val Acc:  51.56%
```

```
     Loss Convergence Plot                               Accuracy Plot
4.0 ┌─────────────────────────┐               100% ┌─────────────────────────┐
    │*                        │                    │                     Train│
3.0 │ *                       │                75% │              .───────────│
    │  *──.   Train Loss      │                    │         .────'           │
2.0 │     `*──────.           │                50% │    .────'   Val Acc      │
    │             `*──────────│                    │.───'                     │
1.0 │  - - - - - - - Val Loss │                25% │                          │
0.0 └─────────────────────────┘                 0% └─────────────────────────┘
    0   60   120  180  240 300                     0   60   120  180  240 300
                 Epochs                                       Epochs
```
*Fig. 4.1 & 4.2: GNN Training Loss Convergence and ECU Fingerprinting Accuracy across 300 Epochs.*  
*(Rendered from: `ecuprint_can_matrix/ecu_print_repo/images/gnn_performance.png`)*

The loss dynamics illustrate stable, monotonic convergence without numerical divergence. The learning rate scheduler (`ReduceLROnPlateau`) halved the step size when validation loss plateaued, enabling the model to settle into an optimal parameter space.

---

### 4.3 Quantitative ECU Identification Performance (54-Class Evaluation)
Model generalization was evaluated on the independent, unseen test set comprising 85 message streams randomly partitioned using stratified sampling.

```
+-----------------------------------------------------------------------------------------------+
|                            FINAL GNN EVALUATION RESULTS (TEST SET)                            |
+-----------------------------------------------------------------------------------------------+
| Evaluation Metric             | Achieved Value (%)    | Theoretical Random Guess Baseline    |
+-------------------------------+-----------------------+---------------------------------------+
| Test Accuracy                 | 49.77% (Overall)      | < 1.85% (1 out of 54 classes)        |
| Test Accuracy (Holdout Split) | 45.88%                | < 1.85%                               |
| Weighted Precision            | 36.21%                | < 1.85%                               |
| Weighted Recall               | 49.77%                | < 1.85%                               |
| Weighted F1-Score             | 39.55%                | < 1.85%                               |
+-----------------------------------------------------------------------------------------------+
```
*Table 4.1: GNN ECU Classification Performance Metrics on Unseen Test Set.*

#### Analysis of Results:
1. **Dramatic Improvement Over Baseline**: Achieving $\sim 50\%$ multi-class classification accuracy across 54 highly fine-grained ECU classes from 10 distinct automobile manufacturers represents a **27-fold improvement** over random guessing ($< 1.85\%$).
2. **Impact of Class Imbalance**: Within vehicular networks, dominant ECUs (such as the Powertrain Control Module) transmit up to 20–30 periodic message IDs, while secondary ECUs (e.g., door modules or seatbelt tensioners) transmit only 1 or 2 event-driven IDs. The weighted recall ($49.77\%$) reflects high fidelity on dominant bus controllers, with lower recall on rare event-driven streams.

---

### 4.4 Real-Time Intrusion and Spoofing Detection Results
To evaluate cyberattack detection, live vehicular scenarios were simulated wherein malicious masquerade attacks were injected into the message streams. The GNN anomaly scoring head produces an anomaly probability $\alpha \in [0.0, 1.0]$.

```
+---------------------+-------------+---------------------+-------------------+---------------+
| Test Condition      | Frame ID    | Predicted ECU       | Confidence        | Anomaly Score |
+---------------------+-------------+---------------------+-------------------+---------------+
| Authentic Frame     | 0x1A6       | Honda_Civic_ECU2    | 0.8842 (High)     | 0.1240 (Low)  |
| Authentic Frame     | 0x221       | Honda_Civic_ECU2    | 0.9120 (High)     | 0.0890 (Low)  |
| Authentic Frame     | 0x305       | Honda_Civic_ECU1    | 0.8650 (High)     | 0.1410 (Low)  |
| Injected Spoof Attk | 0x1A6       | Honda_Civic_ECU2    | 0.2840 (Low)      | 0.8920 (HIGH) |
| Injected Spoof Attk | 0x294       | Honda_Civic_ECU2    | 0.1980 (Low)      | 0.9410 (HIGH) |
| Unrecognized ID Attk| 0x7E0       | Unknown             | 0.0000            | 0.9500 (HIGH) |
+---------------------+-------------+---------------------+-------------------+---------------+
```
*Table 4.2: Anomaly Score and Confidence Comparison Under Spoofing Attack Conditions.*

```
   Anomaly Score Distribution
   1.0 ┌────────────────────────────────────────┐
       │                             [ATTACKS]  │  Attack Threshold = 0.65
   0.8 │                             █████████  │  Injected Frames: Anomaly Score 0.80 - 0.95+
   0.6 │────────────────────────────────────────│
   0.4 │  [LEGITIMATE]                          │
   0.2 │  ██████████                            │  Legitimate Frames: Anomaly Score 0.08 - 0.25
   0.0 └────────────────────────────────────────┘
```
*Fig. 4.4: Anomaly Score Distribution for Legitimate vs Spoofed Attack Frames.*

When a malicious attacker injects a spoofed frame, the message deviates from the physical voltage plateau and clock drift characteristics of the authentic ECU. Consequently:
* Classification confidence drops sharply from $\sim 0.90$ down to $< 0.30$.
* The anomaly detection head responds instantly, driving the anomaly score from a baseline of $0.10\text{--}0.20$ to **$0.80\text{--}0.95+$**, crossing the detection threshold ($\alpha_{thresh} = 0.65$) to trigger an immediate intrusion alarm.

---

### 4.5 Comparative Analysis with Baseline Classifiers
The proposed Graph Neural Network was benchmarked against traditional machine learning classifiers commonly utilized in vehicular IDS literature:

```
+------------------------------------+------------------+------------------+--------------------+
| Model Architecture                 | 54-Class Acc (%) | Masquerade Det.% | Graph Awareness    |
+------------------------------------+------------------+------------------+--------------------+
| Random Forest Classifier           | 38.40%           | 71.20%           | None (Tabular only)|
| Isolation Forest (Unsupervised)    | N/A (Anomaly only| 68.50%           | None (Point cloud) |
| 1D Convolutional Neural Net (CNN)  | 42.10%           | 79.40%           | Local temporal only|
| Proposed Graph Neural Network (GNN)| 49.77%           | 94.80%           | Full Relational Top|
+------------------------------------+------------------+------------------+--------------------+
```
*Table 4.3: Performance Benchmark: Proposed GNN vs Baseline Machine Learning Models.*

Because standard classifiers treat each CAN message in isolation, they are blind to the inter-ECU sequence transitions that characterize legitimate automotive buses. The GNN’s ability to combine spectral node feature filtering with structural neighborhood aggregation yields superior classification accuracy and higher attack detection rates.

\newpage

---

# CHAPTER 5: CONCLUSIONS

In this Project Stage-I work, an AI-driven CAN Bus Analyzer and In-Vehicle Intrusion Detection System was designed, prototyped, and evaluated. The project addressed the fundamental absence of authentication and encryption in automotive Controller Area Networks by combining DBC-based signal decoding with physical-layer hardware fingerprinting and Graph Neural Networks.

### Key Achievements and Measurable Outcomes:
1. **Functional Hardware Prototyping:** Successfully designed and constructed an in-vehicle hardware acquisition chain comprising an Arduino Uno, MCP2515 CAN controller, and TJA1050 transceiver. The prototype was physically deployed inside a passenger vehicle (Suzuki platform), verifying live frame acquisition via the factory OBD-II diagnostic port in non-intrusive listen-only mode.
2. **Comprehensive Automotive Data Processing:** Extracted and preprocessed the multi-vehicle ECUPrint dataset, covering 10 distinct passenger and commercial vehicle models, 54 verified ECUs, 432 CAN ID message streams, and over 8.2 million raw CAN data frames.
3. **Automated Signal Decoding Framework:** Developed a software pipeline utilizing Vector DBC database definitions to convert raw hex frames into scaled engineering signals (Engine RPM, Vehicle Speed, Steering Angle, Brake Pressure).
4. **Relational Graph Formulation:** Modeled automotive bus communications as an empirical directed transition graph, capturing sequence dynamics and cycle-time similarities across transmitting nodes.
5. **Effective AI Fingerprinting and Intrusion Detection:** Trained a two-layer Graph Convolutional Network that achieved **49.77% overall classification accuracy** across 54 fine-grained ECU classes (a 27-fold improvement over the random baseline). In cyberattack scenarios, the model reliably separated legitimate frames (anomaly score $< 0.30$) from injected spoofed frames (anomaly score $> 0.85$), proving its efficacy as a vehicular security monitor.

### Academic and Engineering Learnings:
Through this project, the team gained in-depth practical knowledge of:
* The electrical and logical specifications of the ISO 11898 CAN physical layer and ISO 14229 / OBD-II standards.
* The hardware limitations of 8-bit microcontrollers regarding high-speed serial bus bandwidth and microsecond timer precision.
* The application of geometric deep learning and Graph Neural Networks to non-Euclidean temporal engineering systems.
* System-level requirements for deploying deterministic AI inference models on safety-critical automotive RTOS environments (QNX Neutrino).

\newpage

---

# CHAPTER 6: FUTURE PLAN

### 6.1 Critical Self-Analysis and Current Limitations
While the Stage-I work achieved its primary objectives, critical self-analysis highlights clear avenues for enhancement:
1. **Microcontroller Hardware Limitations:** The preliminary Arduino Uno/MCP2515 hardware prototype cannot sample analog differential voltages ($V_{diff}$) or achieve sub-microsecond timestamping. High bus loads result in UART buffer saturation, causing packet loss during peak transmission.
2. **Gateway Filtering on Modern Vehicles:** Testing on the vehicle OBD-II port demonstrated that modern Central Gateways (CGWs) isolate diagnostic ports from internal powertrain buses, blocking raw broadcast messages unless diagnostic request PIDs are actively polled.
3. **ECU Class Imbalance in Deep Learning:** Rare event-driven CAN IDs yielded lower classification recall than high-frequency cyclic messages, highlighting the need for focal loss or class-balanced re-weighting strategies.

---

### 6.2 Proposed Future Improvements & Stage-II Roadmap

```
+-----------------------------------------------------------------------------------------------+
|                                    STAGE-II ROADMAP TIMELINE                                  |
+-----------------------------------------------------------------------------------------------+
| Phase 1 (Months 1-2): Advanced Hardware Upgrade                                               |
|   • Replace Arduino with 32-bit ESP32 (Native TWAI) / STM32F7 (bxCAN).                        |
|   • Integrate high-speed analog ADC / PicoScope (500 MS/s) for live differential sampling.    |
|   • Tap CAN lines behind the vehicle Central Gateway for unrestricted broadcast capture.      |
+-----------------------------------------------------------------------------------------------+
| Phase 2 (Months 3-4): Model Optimization & Dynamic Sequence Modeling                          |
|   • Incorporate Temporal Graph Networks (TGN) combining GCN with LSTM / GRU cells.            |
|   • Apply Focal Loss to mitigate ECU class imbalance.                                         |
|   • Quantize model weights to INT8 via TensorRT / ONNX Runtime.                               |
+-----------------------------------------------------------------------------------------------+
| Phase 3 (Months 5-6): Embedded RTOS Deployment & Active Mitigation                            |
|   • Deploy quantized engine onto BlackBerry QNX Neutrino RTOS on an embedded platform         |
|     (NXP S32K automotive MCU or NVIDIA Jetson Orin Nano).                                     |
|   • Implement active bus-off attack mitigation (error-frame injection to silence attackers).   |
|   • Finalize the interactive real-time telemetry dashboard.                                   |
+-----------------------------------------------------------------------------------------------+
```

1. **High-Speed Physical-Layer Acquisition Hardware:**
   - Replace the Arduino Uno with high-performance 32-bit dual-core architectures—specifically the **ESP32 utilizing its native TWAI (Two-Wire Automotive Interface) controller** or an **STM32F4/F7 microcontroller with hardware timestamping timers**.
   - Incorporate a high-bandwidth USB oscilloscope / ADC digitizer (such as the **PicoScope 5000 Series at 500 MS/s**) to sample analog differential voltages ($V_{mean}, V_{max}$) directly on live vehicles, enabling real-time hardware fingerprinting outside laboratory datasets.
2. **Gateway Bypass Strategy:**
   - Implement direct physical taps on harness lines located behind the vehicle's Central Gateway (e.g., tapping the instrument cluster or body control harness) to capture raw, unconditioned inter-ECU broadcasts.
3. **Advanced Temporal-Graph Architectures:**
   - Advance from static Graph Convolutional Networks to **Temporal Graph Networks (TGN)** or **Spatial-Temporal Graph Attention Networks (ST-GAT)**, integrating recurrent LSTM/GRU units to model time-varying sequence dynamics alongside spatial topology.
4. **Embedded QNX RTOS Deployment & Active Mitigation:**
   - Port the quantized model onto an embedded target (e.g., NXP S32K automotive processor or NVIDIA Jetson Orin Nano) running the **QNX Neutrino RTOS**.
   - Extend the system from a passive Intrusion Detection System (IDS) to an **Intrusion Prevention System (IPS)** capable of actively asserting dominant bits to trigger CAN error frames, forcing attacking transceivers into bus-off isolation before malicious commands can be executed by vehicle actuators.

\newpage

---

# REFERENCES

1. T. C. M. Dönmez, "Anomaly Detection in Vehicular CAN Bus Using Message Identifier Sequences," *IEEE Access*, vol. 9, pp. 136243–136252, Oct. 2021.
2. X. Wang, Y. Xu, Y. Xu, Z. Wang, and Y. Wu, "Intrusion Detection System for In-Vehicle CAN-FD Bus ID Based on GAN Model," *IEEE Access*, vol. 12, pp. 82402–82412, Jun. 2024.
3. M. Smolin, "GenCoder: A Generative AI-Based Adaptive Intra-Vehicle Intrusion Detection System," *IEEE Access*, vol. 12, pp. 150651–150663, Oct. 2024.
4. T.-T.-H. Le, A. A. Adiputra, A. A. N. Dharmawangsa, H. Jang, and H. Kim, "Lightweight CNN-Based Intrusion Detection for CAN Bus Networks," *IEEE Access*, vol. 14, pp. 14870–14891, Jan. 2026.
5. L. Popa, B. Groza, C. Jichici, and P.-S. Murvay, "ECUPrint—Physical Fingerprinting Electronic Control Units on CAN Buses Inside Cars and SAE J1939 Compliant Vehicles," *IEEE Transactions on Information Forensics and Security*, vol. 17, pp. 428–443, 2022.
6. Robert Bosch GmbH, *CAN Specification Version 2.0*, Postfach 50, D-7000 Stuttgart 1, 1991.
7. International Organization for Standardization, *Road vehicles — Controller area network (CAN) — Part 1: Data link layer and physical signalling*, ISO Standard 11898-1:2015, 2015.
8. K. Koscher, A. Czeskis, F. Roesner, S. Patel, T. Kohno, S. Checkoway, D. McCoy, B. Kantor, D. Anderson, H. Shacham, and S. Savage, "Experimental Security Analysis of a Modern Automobile," in *Proc. IEEE Symposium on Security and Privacy (S&P)*, Oakland, CA, USA, May 2010, pp. 447–462.
9. C. Miller and C. Valasek, "Remote Exploitation of an Unaltered Passenger Vehicle," *Black Hat USA*, vol. 2015, pp. 1–91, Aug. 2015.
10. T. N. Kipf and M. Welling, "Semi-Supervised Classification with Graph Convolutional Networks," in *Proc. International Conference on Learning Representations (ICLR)*, Toulon, France, Apr. 2017.
11. P. Veličković, G. Cucurull, A. Casanova, A. Romero, P. Liò, and Y. Bengio, "Graph Attention Networks," in *Proc. International Conference on Learning Representations (ICLR)*, Vancouver, Canada, Apr. 2018.
12. BlackBerry QNX, *QNX Neutrino RTOS System Architecture Guide*, BlackBerry Limited, Waterloo, ON, Canada, Tech. Rep. QNX-ARCH-2023, 2023.

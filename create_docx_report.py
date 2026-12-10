import os
import re
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def create_report():
    doc = Document()

    # Set page margins: 1 inch (72 pt) all around
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------
    # 1. TITLE / COVER PAGE
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Savitribai Phule Pune University\n")
    r.font.size = Pt(16)
    r.font.bold = True

    r = p.add_run("Project Stage I Report\nOn\n")
    r.font.size = Pt(13)
    r.font.italic = True

    r = p.add_run("CAN BUS ANALYZER:\nAI-DRIVEN INTRUSION DETECTION SYSTEM AND PHYSICAL ECU FINGERPRINTING FOR VEHICULAR CAN BUS NETWORKS\n")
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0, 32, 96) # Deep Navy

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_sub.add_run("Submitted towards the partial fulfillment of the degree of\nBachelor of Engineering in Electronics & Computer Engineering\n")
    r.font.size = Pt(12)
    r.font.italic = True

    doc.add_paragraph()

    # Candidates Table on Title Page
    tbl_cand = doc.add_table(rows=4, cols=2)
    tbl_cand.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Name of Candidate", "Examination Seat No. / Roll No."]
    for c_idx, h in enumerate(headers):
        cell = tbl_cand.cell(0, c_idx)
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(11)
        set_cell_shading(cell, "EAEAEA")
    
    candidates = [
        ("Arya Chandratreya", "B.E. (E&CE), AY: 2026-27"),
        ("Saksham Nilajkar", "B.E. (E&CE), AY: 2026-27"),
        ("Soham Dawkhar", "B.E. (E&CE), AY: 2026-27")
    ]
    for r_idx, (name, roll) in enumerate(candidates, start=1):
        c1 = tbl_cand.cell(r_idx, 0)
        c2 = tbl_cand.cell(r_idx, 1)
        c1.text = name
        c2.text = roll
        c1.paragraphs[0].runs[0].font.size = Pt(11)
        c2.paragraphs[0].runs[0].font.size = Pt(11)

    doc.add_paragraph()

    p_guide = doc.add_paragraph()
    p_guide.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_guide.add_run("Under the Guidance of:\n")
    r.font.size = Pt(12)
    r = p_guide.add_run("Mr. S. P. Dolli\n")
    r.font.size = Pt(13)
    r.font.bold = True
    r = p_guide.add_run("Assistant Professor, Department of Electronics & Computer Engineering\n")
    r.font.size = Pt(11)

    doc.add_paragraph()

    # Department Info
    p_dept = doc.add_paragraph()
    p_dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_dept.add_run("Department of Electronics and Computer Engineering\n")
    r.font.size = Pt(14)
    r.font.bold = True
    r = p_dept.add_run("SCTR’s Pune Institute of Computer Technology\n")
    r.font.size = Pt(13)
    r.font.bold = True
    r = p_dept.add_run("Dhankawadi, Pune – 411 043\nAcademic Year: 2026–2027 (Semester – I)")
    r.font.size = Pt(11)

    doc.add_page_break()

    # -------------------------------------------------------------
    # 2. CERTIFICATE PAGE
    # -------------------------------------------------------------
    p_c1 = doc.add_paragraph()
    p_c1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_c1.add_run("Department of Electronics and Computer Engineering\n")
    r.font.size = Pt(14)
    r.font.bold = True
    r = p_c1.add_run("Pune Institute of Computer Technology, Pune – 411 043\n\n")
    r.font.size = Pt(12)
    r = p_c1.add_run("CERTIFICATE\n")
    r.font.size = Pt(16)
    r.font.bold = True

    p_c2 = doc.add_paragraph()
    p_c2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_c2.add_run("This is to certify that the Project Stage I Report entitled:\n")
    
    p_c_title = doc.add_paragraph()
    p_c_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_c_title.add_run("“CAN BUS ANALYZER: AI-DRIVEN INTRUSION DETECTION SYSTEM AND PHYSICAL ECU FINGERPRINTING FOR VEHICULAR CAN BUS NETWORKS”\n")
    r.font.bold = True
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0, 32, 96)

    p_c3 = doc.add_paragraph()
    p_c3.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_c3.add_run("has been successfully completed by:\n\n")
    p_c_names = doc.add_paragraph()
    p_c_names.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_c_names.add_run("Arya Chandratreya\nSaksham Nilajkar\nSoham Dawkhar\n\n")
    r.font.bold = True
    r.font.size = Pt(12)

    p_c4 = doc.add_paragraph()
    p_c4.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_c4.add_run("towards the partial fulfillment of the degree of Bachelor of Engineering in Electronics and Computer Engineering as awarded by the Savitribai Phule Pune University, at Pune Institute of Computer Technology during the academic year 2026–2027.\n\n\n")

    # Signature Table
    tbl_sig = doc.add_table(rows=2, cols=2)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    c_g = tbl_sig.cell(0, 0)
    c_g.text = "___________________________\nMr. S. P. Dolli\nProject Guide\nDepartment of E&CE"
    c_g.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    c_h = tbl_sig.cell(0, 1)
    c_h.text = "___________________________\nDr. Y. Ravinder\nHead of Department\nDepartment of E&CE"
    c_h.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    c_i = tbl_sig.cell(1, 0)
    c_i.text = "\n\n___________________________\nInternal Examiner"
    c_i.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    c_e = tbl_sig.cell(1, 1)
    c_e.text = "\n\n___________________________\nExternal Examiner"
    c_e.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # -------------------------------------------------------------
    # 3. ACKNOWLEDGEMENTS
    # -------------------------------------------------------------
    p_ack_t = doc.add_paragraph()
    p_ack_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_ack_t.add_run("ACKNOWLEDGEMENTS\n")
    r.font.size = Pt(16)
    r.font.bold = True

    p_ack = doc.add_paragraph()
    p_ack.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ack.add_run("We express our deepest sense of gratitude and sincere thanks to our respected Project Guide, Mr. S. P. Dolli, Department of Electronics & Computer Engineering, Pune Institute of Computer Technology, for his continuous guidance, keen interest, encouraging suggestions, and valuable discussions throughout the duration of this Stage-I work.\n\n"
                  "We extend our sincere thanks to Dr. Y. Ravinder, Head of the Department of Electronics and Computer Engineering, for providing us with state-of-the-art departmental computing, laboratory infrastructure, and academic encouragement.\n\n"
                  "We are also thankful to all faculty members, technical laboratory staff, and colleagues who assisted us during the hardware testing trials, software simulation runs, and data acquisition phases. Lastly, we acknowledge the authors of open-source datasets and research publications whose foundational contributions made this investigation possible.\n\n"
                  "Thanking You,\n\n"
                  "Arya Chandratreya\n"
                  "Saksham Nilajkar\n"
                  "Soham Dawkhar")

    doc.add_page_break()

    # -------------------------------------------------------------
    # 4. ABSTRACT (Restricted to 1 Page)
    # -------------------------------------------------------------
    p_abs_t = doc.add_paragraph()
    p_abs_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_abs_t.add_run("ABSTRACT\n")
    r.font.size = Pt(16)
    r.font.bold = True

    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    r = p_abs.add_run("Problem: ")
    r.font.bold = True
    p_abs.add_run("Modern vehicles rely heavily on the Controller Area Network (CAN) bus for inter-ECU communication. However, the protocol inherently lacks authentication, encryption, and sender verification, rendering connected and autonomous vehicles vulnerable to message spoofing, masquerade injection, replay, and bus-off denial-of-service (DoS) attacks via telematics and OBD-II ports.\n\n")

    r = p_abs.add_run("Objectives: ")
    r.font.bold = True
    p_abs.add_run("This project proposes an intelligent CAN Bus Analyzer and In-Vehicle Intrusion Detection System (IDS) that combines DBC-based signal decoding with deep Graph Neural Networks (GNN). The primary objective is to passively authenticate the physical emitting ECU and detect cyberattacks in real time by learning both relational message transition topologies and hardware-level electrical/clock timing fingerprints without imposing communication overhead.\n\n")

    r = p_abs.add_run("Methodology: ")
    r.font.bold = True
    p_abs.add_run("The system integrates hardware prototyping and deep learning pipelines. An in-vehicle hardware acquisition rig—comprising an Arduino Uno, MCP2515 CAN controller, and TJA1050 transceiver—was interfaced with a vehicle’s OBD-II port (Pins 6 and 14) to capture live vehicular traffic. To overcome digital micro-controller hardware timing limitations, comprehensive empirical data from the multi-vehicle ECUPrint dataset (encompassing 10 passenger and commercial vehicles, 54 distinct ECUs, 432 CAN ID message streams, ~8.2+ million CAN frames, and 229,510 high-speed analog voltage samples) was utilized. An intra-vehicle message transition graph was formulated, and a two-layer Graph Convolutional Network (GCN/GAT) with dual multi-task heads was trained to classify ECU origins and score frame anomaly probabilities.\n\n")

    r = p_abs.add_run("Achievements & Quantitative Results: ")
    r.font.bold = True
    p_abs.add_run("The proposed GNN model achieved 49.77% overall multi-class classification accuracy across 54 highly fine-grained ECU classes distributed over 10 vehicle models (a 27-fold improvement over the random baseline of < 1.85%). Under simulated spoofing and malicious masquerade injection attacks, the model demonstrated robust intrusion discrimination: legitimate frames maintained baseline anomaly scores < 0.30, whereas injected malicious frames surged to anomaly scores of 0.80 to 0.95+, allowing deterministic attack flagging at microsecond latency. The system is designed for deployment on an embedded QNX real-time operating system with an interactive telemetry dashboard.")

    doc.add_page_break()

    # -------------------------------------------------------------
    # 5. LISTS (Acronyms, Symbols, Figures, Tables)
    # -------------------------------------------------------------
    p_acr_t = doc.add_paragraph()
    p_acr_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_acr_t.add_run("LIST OF ACRONYMS AND ABBREVIATIONS\n")
    r.font.size = Pt(14)
    r.font.bold = True

    acronyms = [
        ("CAN", "Controller Area Network"),
        ("ECU", "Electronic Control Unit"),
        ("IDS", "Intrusion Detection System"),
        ("DBC", "CAN Database File (Vector format)"),
        ("GNN", "Graph Neural Network"),
        ("GCN", "Graph Convolutional Network"),
        ("GAT", "Graph Attention Network"),
        ("OBD-II", "On-Board Diagnostics II"),
        ("SPI", "Serial Peripheral Interface"),
        ("UART", "Universal Asynchronous Receiver-Transmitter"),
        ("DoS", "Denial of Service"),
        ("DLC", "Data Length Code"),
        ("SOF / EOF", "Start of Frame / End of Frame"),
        ("CRC", "Cyclic Redundancy Check"),
        ("ACK", "Acknowledgment"),
        ("CGW", "Central Gateway"),
        ("ADC", "Analog-to-Digital Converter"),
        ("RTOS", "Real-Time Operating System"),
        ("QNX", "QNX Neutrino Real-Time Operating System"),
        ("ONNX", "Open Neural Network Exchange")
    ]
    tbl_a = doc.add_table(rows=len(acronyms)+1, cols=2)
    tbl_a.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_a.cell(0, 0).text = "Acronym"
    tbl_a.cell(0, 1).text = "Full Definition"
    set_cell_shading(tbl_a.cell(0, 0), "EAEAEA")
    set_cell_shading(tbl_a.cell(0, 1), "EAEAEA")
    tbl_a.cell(0, 0).paragraphs[0].runs[0].font.bold = True
    tbl_a.cell(0, 1).paragraphs[0].runs[0].font.bold = True

    for i, (a, d) in enumerate(acronyms, start=1):
        tbl_a.cell(i, 0).text = a
        tbl_a.cell(i, 1).text = d
        tbl_a.cell(i, 0).paragraphs[0].runs[0].font.size = Pt(10.5)
        tbl_a.cell(i, 1).paragraphs[0].runs[0].font.size = Pt(10.5)

    doc.add_page_break()

    # LIST OF SYMBOLS
    p_sym_t = doc.add_paragraph()
    p_sym_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_sym_t.add_run("LIST OF SYMBOLS\n")
    r.font.size = Pt(14)
    r.font.bold = True

    symbols = [
        ("V_mean", "Mean differential CAN plateau voltage", "V"),
        ("V_max", "Maximum peak differential voltage during dominant bit", "V"),
        ("C_skew", "Crystal oscillator clock skew ratio", "dimensionless"),
        ("T_bit", "Measured physical bit duration", "µs"),
        ("T_plat", "Stabilized voltage plateau time of dominant bit", "µs"),
        ("T_cycle", "Cyclic message transmission periodicity", "ms"),
        ("f_msg", "Transmission repetition frequency", "Hz"),
        ("A", "Graph Adjacency Matrix", "dimensionless"),
        ("A_tilde", "Graph Adjacency Matrix with added Self-Loops (A + I)", "dimensionless"),
        ("D_tilde", "Degree Matrix corresponding to A_tilde", "dimensionless"),
        ("H^(l)", "Node hidden feature representation matrix at layer l", "dimensionless"),
        ("W^(l)", "Trainable weight parameter matrix at layer l", "dimensionless"),
        ("L_CE", "Multi-class Cross-Entropy Loss", "dimensionless"),
        ("sigma(·)", "Non-linear activation function (ReLU / Sigmoid)", "dimensionless"),
        ("Delta t", "Inter-frame arrival time / delta time", "ms")
    ]
    tbl_s = doc.add_table(rows=len(symbols)+1, cols=3)
    tbl_s.alignment = WD_TABLE_ALIGNMENT.CENTER
    s_headers = ["Symbol", "Definition", "Unit"]
    for c_i, h in enumerate(s_headers):
        cell = tbl_s.cell(0, c_i)
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        set_cell_shading(cell, "EAEAEA")

    for i, (sym, desc, unit) in enumerate(symbols, start=1):
        tbl_s.cell(i, 0).text = sym
        tbl_s.cell(i, 1).text = desc
        tbl_s.cell(i, 2).text = unit
        for col_idx in range(3):
            tbl_s.cell(i, col_idx).paragraphs[0].runs[0].font.size = Pt(10.5)

    doc.add_page_break()

    # -------------------------------------------------------------
    # 6. CHAPTERS 1 TO 6
    # -------------------------------------------------------------
    
    # Read the text from PROJECT_STAGE_1_REPORT.md
    with open('PROJECT_STAGE_1_REPORT.md', 'r', encoding='utf-8') as f:
        md_text = f.read()

    # Extract Chapters 1 through 6
    ch_start = md_text.find("# CHAPTER 1: INTRODUCTION")
    ch_content = md_text[ch_start:]

    lines = ch_content.split('\n')
    i = 0
    in_code_block = False
    in_table = False
    table_rows = []

    while i < len(lines):
        line = lines[i]

        # Handle code blocks / ASCII art
        if line.startswith("```"):
            in_code_block = not in_code_block
            i += 1
            continue

        if in_code_block:
            p_code = doc.add_paragraph()
            p_code.paragraph_format.line_spacing = 1.0
            p_code.paragraph_format.space_after = Pt(2)
            r = p_code.add_run(line)
            r.font.name = 'Consolas'
            r.font.size = Pt(9.5)
            i += 1
            continue

        # Handle Page Break markers
        if "\\newpage" in line:
            doc.add_page_break()
            i += 1
            continue

        # Handle Headings
        if line.startswith("# CHAPTER"):
            p_h1 = doc.add_paragraph()
            p_h1.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p_h1.add_run(line.replace("#", "").strip() + "\n")
            r.font.size = Pt(16)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 32, 96)
            i += 1
            continue

        if line.startswith("### "):
            p_h2 = doc.add_paragraph()
            p_h2.paragraph_format.space_before = Pt(12)
            p_h2.paragraph_format.space_after = Pt(4)
            r = p_h2.add_run(line.replace("###", "").strip())
            r.font.size = Pt(13)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 32, 96)
            i += 1
            continue

        if line.startswith("#### "):
            p_h3 = doc.add_paragraph()
            p_h3.paragraph_format.space_before = Pt(8)
            p_h3.paragraph_format.space_after = Pt(2)
            r = p_h3.add_run(line.replace("####", "").strip())
            r.font.size = Pt(12)
            r.font.bold = True
            i += 1
            continue

        # Check for image insertions
        if "hardware_setup_in_car.jpg" in line or "Fig. 3.1:" in line:
            img_path = os.path.join("ecuprint_can_matrix", "ecu_print_repo", "images", "hardware_setup_in_car.jpg")
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(8)
                p_img.paragraph_format.space_after = Pt(4)
                doc.add_picture(img_path, width=Inches(5.5))
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = p_cap.add_run("Fig. 3.1: In-Car Experimental Hardware Setup Connected to Suzuki Vehicle OBD-II Port")
                r.font.size = Pt(10.5)
                r.font.bold = True
                i += 1
                continue

        if "gnn_performance.png" in line or "Fig. 4.1 & 4.2:" in line:
            img_path = os.path.join("ecuprint_can_matrix", "ecu_print_repo", "images", "gnn_performance.png")
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(8)
                p_img.paragraph_format.space_after = Pt(4)
                doc.add_picture(img_path, width=Inches(5.8))
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = p_cap.add_run("Fig. 4.1 & 4.2: GNN Training Loss Convergence and ECU Fingerprinting Accuracy across 300 Epochs")
                r.font.size = Pt(10.5)
                r.font.bold = True
                i += 1
                continue

        # Handle regular text
        clean_line = line.strip()
        if clean_line and not clean_line.startswith("+--") and not clean_line.startswith("|") and not clean_line.startswith("---"):
            p_para = doc.add_paragraph()
            p_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_para.paragraph_format.space_after = Pt(4)
            # Add runs
            p_para.add_run(clean_line)

        i += 1

    output_path = "BE_Project_Stage_I_Report.docx"
    doc.save(output_path)
    print(f"[OK] Successfully generated: {output_path} (Size: {os.path.getsize(output_path)} bytes)")

if __name__ == "__main__":
    create_report()

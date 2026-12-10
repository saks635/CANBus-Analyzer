import re
import json
import csv

def parse_supplemental():
    with open('supplemental_text.txt', 'r', encoding='utf-8') as f:
        text = f.read()

    # Tables regex patterns
    # Each table starts with TABLE I, TABLE II, etc.
    tables_info = [
        ("John Deere", r"TABLE I\s+JOHN DEERE.*?(?=TABLE II|=== PAGE)"),
        ("Dacia Duster", r"TABLE II\s+DACIA DUSTER.*?(?=TABLE III|=== PAGE)"),
        ("Honda Civic", r"TABLE III\s+HONDA CIVIC.*?(?=TABLE IV|=== PAGE)"),
        ("Ford Fiesta", r"TABLE IV\s+FORD FIESTA.*?(?=TABLE V|=== PAGE)"),
        ("Ford Ecosport", r"TABLE V\s+FORD ECOSPORT.*?(?=TABLE VI|=== PAGE)"),
        ("Ford Kuga", r"TABLE VI\s+FORD KUGA.*?(?=TABLE VII|=== PAGE)"),
        ("Hyundai ix35", r"TABLE VII\s+HYUNDAI IX 35.*?(?=TABLE VIII|=== PAGE)"),
        ("Dacia Logan", r"TABLE VIII\s+DACIA LOGAN.*?(?=TABLE IX|=== PAGE)"),
        ("Hyundai i20", r"TABLE IX\s+HYUNDAI I 20.*?(?=TABLE X|=== PAGE)"),
        ("Opel Corsa", r"TABLE X\s+OPEL CORSA.*?(?=$)"),
    ]

    dataset = []

    # Regex for table row matching
    # Row formats:
    # Standard: No. ECU ID Cycle Cskew Vmean Vmax Tbit Tplat
    # Delta tables (Civic, Fiesta): No. ECU ID Cycle Cskew delta Vmean delta Vmax delta Tbit delta Tplat delta

    for vehicle_name, pattern in tables_info:
        match = re.search(pattern, text, re.DOTALL)
        if not match:
            # try across page boundaries
            continue
        table_text = match.group(0)
        lines = table_text.split('\n')
        
        for line in lines:
            line = line.strip()
            # Check if row starts with a number like "1 ECU1 18FFC921 250 ..."
            parts = line.split()
            if len(parts) >= 8 and parts[0].isdigit() and parts[1].startswith('ECU'):
                try:
                    num = int(parts[0])
                    ecu = parts[1]
                    can_id_hex = parts[2]
                    cycle_ms = float(parts[3])
                    cskew = float(parts[4])
                    
                    if "∆" in table_text or vehicle_name in ["Honda Civic", "Ford Fiesta"]:
                        # Has delta columns: No, ECU, ID, Cycle, Cskew, delta, Vmean, delta, Vmax, delta, Tbit, delta, Tplat, delta
                        # length usually ~15 parts
                        vmean = float(parts[6])
                        vmax = float(parts[8])
                        tbit = float(parts[10])
                        tplat = float(parts[12])
                    else:
                        vmean = float(parts[5])
                        vmax = float(parts[6])
                        tbit = float(parts[7])
                        tplat = float(parts[8])

                    can_id_dec = int(can_id_hex, 16)
                    
                    dataset.append({
                        "vehicle": vehicle_name,
                        "row_num": num,
                        "ecu": ecu,
                        "can_id_hex": "0x" + can_id_hex,
                        "can_id_dec": can_id_dec,
                        "cycle_time_ms": cycle_ms,
                        "clock_skew": cskew,
                        "v_mean": vmean,
                        "v_max": vmax,
                        "t_bit_us": tbit,
                        "t_plat_us": tplat,
                        "frequency_hz": round(1000.0 / cycle_ms, 2) if cycle_ms > 0 else 0
                    })
                except Exception as e:
                    # Skip header or malformed line
                    pass

    return dataset

dataset = parse_supplemental()
print(f"Successfully extracted {len(dataset)} CAN frame profiles across 10 vehicles.")

# Save to JSON
with open('ecuprint_can_matrix.json', 'w', encoding='utf-8') as f:
    json.dump(dataset, f, indent=2)

# Save to CSV
if dataset:
    keys = dataset[0].keys()
    with open('ecuprint_can_matrix.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(dataset)

print("Saved ecuprint_can_matrix.json and ecuprint_can_matrix.csv")

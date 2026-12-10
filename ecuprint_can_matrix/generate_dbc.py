import json
import os

def generate_dbc_files():
    with open('ecuprint_can_matrix.json', 'r', encoding='utf-8') as f:
        dataset = json.load(f)

    # Group by vehicle
    vehicles = {}
    for item in dataset:
        vname = item['vehicle']
        if vname not in vehicles:
            vehicles[vname] = []
        vehicles[vname].append(item)

    os.makedirs('dbc_files', exist_ok=True)

    for vname, msg_list in vehicles.items():
        filename = f"dbc_files/{vname.lower().replace(' ', '_')}.dbc"
        ecus = sorted(list(set(m['ecu'] for m in msg_list)))
        
        lines = []
        lines.append('VERSION ""\n')
        lines.append('NS_ :\n')
        lines.append('BS_:\n')
        lines.append(f"BU_: {' '.join(ecus)}\n\n")

        for m in msg_list:
            can_id_dec = m['can_id_dec']
            msg_name = f"MSG_{m['ecu']}_{m['can_id_hex'][2:].upper()}"
            dlc = 8
            ecu = m['ecu']
            cycle_ms = int(m['cycle_time_ms'])
            
            lines.append(f"BO_ {can_id_dec} {msg_name}: {dlc} {ecu}")
            lines.append(f' SG_ Signal_Data : 0|64@1+ (1,0) [0|0] "" {ecu}')
            lines.append('')

        lines.append('\nBA_DEF_ BO_  "GenMsgCycleTime" INT 0 65535;')
        lines.append('BA_DEF_DEF_  "GenMsgCycleTime" 0;')

        for m in msg_list:
            can_id_dec = m['can_id_dec']
            cycle_ms = int(m['cycle_time_ms'])
            lines.append(f'BA_ "GenMsgCycleTime" BO_ {can_id_dec} {cycle_ms};')

        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))

    print(f"Generated DBC database files for {len(vehicles)} vehicles in 'dbc_files/'")

if __name__ == "__main__":
    generate_dbc_files()

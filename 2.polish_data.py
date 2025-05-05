import re
from json import load, dump

pattern = re.compile(r'(본부관|북악관|과학관|공학관|조형관|체육관|법학관|형설관|경영관|경상관|국제관|예술관|미래관|종합복지관|산학협력관|글로벌센터)')

with open('rooms.json', 'r', encoding='utf-8') as data:
    datas = load(data)

records = []

for data in datas:
    records.append({
        'code': data['lendSpaceCd'],
        'place_name': data['rmnmNm'][:pattern.search(data['rmnmNm']).end()],
        'unit_number': data['rmnmNo'],
        'capacity': (int(data['accptPosblPcnt']) if data['accptPosblPcnt'] != '0' else None),
        'image': None
    })

with open('rooms_processed.json', 'w', encoding='utf-8') as data:
    dump(records, data, ensure_ascii=False, indent=2)

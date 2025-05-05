from json import load, dump

import requests

from config import session_id

url = "https://kep.kookmin.ac.kr/adm/afac/AfacsuCtr/findLendUseMthdCtntList.do?menuId=M104551&pgmId=P002506"

headers = {
    'Content-Type': 'text/plain'
}

cookies = {
    'SESSIONID': session_id
}

with open('rooms_processed.json', 'r', encoding='utf-8') as data:
    datas = load(data)

for data in datas:
    payload = f'SSV:utf-8\u001eDataset:dsParam\u001e_RowType_\u001flendSpaceCd:STRING(256)\u001eN\u001f{data["code"]}'
    response = requests.post(url, headers=headers, cookies=cookies, data=payload)
    data['image'] = response.text.split('\u001e')[4].split('\u001f')[17]
    data['image'] = data['image'] if data['image'] != '\u0003' else None

with open('rooms_added_image_url.json', 'w', encoding='utf-8') as data:
    dump(datas, data, ensure_ascii=False, indent=2)

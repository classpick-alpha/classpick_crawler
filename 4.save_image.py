import imghdr
import os.path
import shutil
from json import load, dump
from uuid import uuid4

import requests

with open('rooms_added_image_url.json', 'r', encoding='utf-8') as data:
    datas = load(data)

if os.path.exists('images'):
    shutil.rmtree('images')
os.mkdir('images')

for data in datas:
    url = f"https://kep.kookmin.ac.kr/com/cmsv/FileCtr/findUploadImg.do?fileNo={data['image']}"
    response = requests.get(url)
    uuid = uuid4()
    ext = imghdr.what(None, h=response.content)
    if ext is None:
        data['image'] = None
        continue
    with open(f"images/{uuid}.{ext}", "wb") as f:
        f.write(response.content)
    data['image'] = f'{uuid}.{ext}'

with open('rooms_added_image.json', 'w', encoding='utf-8') as data:
    dump(datas, data, ensure_ascii=False, indent=2)

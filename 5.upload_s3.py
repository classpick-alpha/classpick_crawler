import os.path
from json import load, dump

import boto3

from config import s3_region, s3_access_key, s3_secret_key, s3_bucket

client = boto3.client(
    service_name="s3",
    region_name=s3_region,
    aws_access_key_id=s3_access_key,
    aws_secret_access_key=s3_secret_key
)

with open('rooms_added_image.json', 'r', encoding='utf-8') as data:
    datas = load(data)

for data in datas:
    if data['image'] is None or not os.path.exists(f'images/{data["image"]}'):
        continue
    client.upload_file(f'images/{data["image"]}', s3_bucket, f'rooms/{data["image"]}', ExtraArgs={'ACL': 'public-read'})
    data['image'] = f'https://{s3_bucket}.s3.{s3_region}.amazonaws.com/rooms/{data["image"]}'

with open('rooms_uploaded_image.json', 'w', encoding='utf-8') as data:
    dump(datas, data, ensure_ascii=False, indent=2)

import requests
import os

url = 'http://127.0.0.1:5000/generate'
template_path = r'D:\微信小程序\bank_templates\上塘支行维保报告.docx'
photo_dir = r'D:\微信小程序\bank-report-miniapp\test_photos'

files = {
    'template': open(template_path, 'rb'),
    'photo_0': open(os.path.join(photo_dir, 'test_photo_1.jpg'), 'rb'),
    'photo_1': open(os.path.join(photo_dir, 'test_photo_2.jpg'), 'rb'),
    'photo_2': open(os.path.join(photo_dir, 'test_photo_3.jpg'), 'rb'),
    'photo_3': open(os.path.join(photo_dir, 'test_photo_4.jpg'), 'rb'),
}
data = {'reportDate': '2026-06-01'}

print('发送请求...')
resp = requests.post(url, files=files, data=data)
print(f'Status: {resp.status_code}')

if resp.status_code == 200:
    with open('test_result.docx', 'wb') as f:
        f.write(resp.content)
    size = os.path.getsize('test_result.docx')
    print(f'✅ 成功！文件大小: {size} 字节')
else:
    print(f'❌ 失败: {resp.text[:200]}')

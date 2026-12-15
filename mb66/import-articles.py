from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET,re
ROOT=Path(__file__).parent; SRC=ROOT/'article'; NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
FILES=['mb66','game-bai','no-hu','ban-ca','xo-so','khuyen-mai-mb66','tai-app-mb66','lien-he','nha-cai-mb66','mien-tru-trach-nhiem','dieu-khoan-su-dung','cau-hoi-thuong-gap']
for name in FILES:
 f=SRC/(name+'.docx')
 with ZipFile(f) as z:
  root=ET.fromstring(z.read('word/document.xml')); ps=[]
  for p in root.findall('.//w:p',NS):
   t=''.join(x.text or '' for x in p.findall('.//w:t',NS)).strip()
   if t: ps.append(t)
 (SRC/(name+'.txt')).write_text('\n'.join(ps),encoding='utf8')
 print(name,len(ps))

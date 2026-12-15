from pathlib import Path
from html import escape
from zipfile import ZipFile
import xml.etree.ElementTree as ET
ROOT=Path(__file__).parent; A=ROOT/'assets'
# Extract text from the new source DOCX only when building its dedicated article.
from zipfile import ZipFile
import xml.etree.ElementTree as ET
_docx=ROOT/'article'/'dang-ky-mb66.docx'
_txt=ROOT/'article'/'dang-ky-mb66.txt'
if _docx.exists():
    with ZipFile(_docx) as _z: _xml=ET.fromstring(_z.read('word/document.xml'))
    _ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    _rows=[''.join(t.text or '' for t in p.findall('.//w:t',_ns)).strip() for p in _xml.findall('.//w:p',_ns)]
    _txt.write_text('\n'.join(x for x in _rows if x),encoding='utf8')

base='https://gamemb66.co.com'
pages=[('index.html','','TRANG CHỦ','MB66 – Cổng Game Giải Trí Trực Tuyến'),('game-bai.html','game-bai','Game Bài','Game Bài MB66'),('no-hu.html','no-hu','NỔ HŨ','Nổ Hũ MB66'),('ban-ca.html','ban-ca','BẮN CÁ','Bắn Cá MB66'),('xo-so.html','xo-so','XỔ SỐ','Xổ Số MB66'),('khuyen-mai-mb66.html','khuyen-mai-mb66','KHUYẾN MÃI MB66','Khuyến Mãi MB66'),('tai-app-mb66.html','tai-app-mb66','Tải App MB66','Tải App MB66'),('lien-he.html','lien-he','Liên Hệ','Liên Hệ MB66'),('nha-cai-mb66.html','nha-cai-mb66','Nhà Cái MB66','Nhà Cái MB66'),('mien-tru-trach-nhiem.html','mien-tru-trach-nhiem','Miễn Trừ Trách Nhiệm','Miễn Trừ Trách Nhiệm'),('dieu-khoan-su-dung.html','dieu-khoan-su-dung','Điều Khoản Sử Dụng','Điều Khoản Sử Dụng'),('chinh-sach-bao-mat.html','cau-hoi-thuong-gap','Câu Hỏi Thường Gặp','Câu Hỏi Thường Gặp'),('dang-ky-mb66.html','dang-ky-mb66','Đăng Ký MB66','Đăng Ký MB66')]
nav=pages[:7]+[('blog.html','blog','Blog','Blog')]; footer=pages[7:12]
PUBLISH_DATES={'':'2026-03-30','game-bai':'2026-04-08','no-hu':'2026-04-29','ban-ca':'2026-05-15','xo-so':'2026-05-22','khuyen-mai-mb66':'2026-06-04','tai-app-mb66':'2026-07-10','lien-he':'2026-08-06','nha-cai-mb66':'2026-09-30','cau-hoi-thuong-gap':'2026-09-14','mien-tru-trach-nhiem':'2026-10-16','dieu-khoan-su-dung':'2026-11-06'}

IMAGE_MAP={
'mb66':['mb66-brand-information-overview.webp','mb66-promotion-terms-checklist.webp','mb66-app-source-check.webp'],
'game-bai':['game-bai-mb66-danh-sach.webp','game-bai-mb66-luat-choi.webp','game-bai-mb66-truy-cap.webp'],
'no-hu':['no-hu-mb66-game-categories.webp','no-hu-mb66-game-interface.webp','no-hu-mb66-paytable-rules.webp'],
'ban-ca':['ban-ca-mb66-danh-muc-game.webp','giao-dien-ban-ca-mb66.webp','sung-dan-muc-tieu-ban-ca-mb66.webp'],
'xo-so':['xo-so-mb66-danh-muc.webp','xo-so-mb66-giao-dien-san-pham.webp','xo-so-mb66-quy-tac.webp'],
'khuyen-mai-mb66':['khuyen-mai-mb66-verified-info-table.webp','khuyen-mai-mb66-time-limit-timeline.webp','khuyen-mai-mb66-verify-checklist.webp'],
'tai-app-mb66':['tai-app-mb66-android-apk-install-steps.webp','tai-app-mb66-iphone-safari-home-screen.webp','tai-app-mb66-security-warning-fix.webp'],
'lien-he':['lien-he-mb66-kenh-phan-hoi.webp','lien-he-mb66-bao-loi-noi-dung.webp'],
'nha-cai-mb66':['nha-cai-mb66-thong-tin-thuong-hieu.webp','nha-cai-mb66-bon-nhom-san-pham.webp','nha-cai-mb66-kiem-tra-thong-tin.webp'],
'mien-tru-trach-nhiem':['mien-tru-trach-nhiem-mb66-pham-vi.webp','mien-tru-trach-nhiem-mb66-nguon-tai-app.webp'],
'dieu-khoan-su-dung':['dieu-khoan-su-dung-mb66-pham-vi-quy-tac.webp','dieu-khoan-su-dung-mb66-cookie-quyen-rieng-tu.webp'],
'cau-hoi-thuong-gap':['cau-hoi-thuong-gap-dieu-kien-khuyen-mai-mb66.webp','cau-hoi-thuong-gap-phien-ban-app-mb66.webp'],'dang-ky-mb66':['dang-ky-mb66-nut-dang-ky.webp','dang-ky-mb66-bieu-mau-thong-tin.webp','dang-ky-mb66-nhap-ma-xac-thuc.webp']}

(A/'hero.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 540"><defs><linearGradient id="g"><stop stop-color="#42120e"/><stop offset=".55" stop-color="#9a2918"/><stop offset="1" stop-color="#201417"/></linearGradient><radialGradient id="f"><stop stop-color="#ffc34a" stop-opacity=".8"/><stop offset="1" stop-color="#e85c22" stop-opacity="0"/></radialGradient></defs><path fill="url(#g)" d="M0 0h1600v540H0z"/><circle cx="1250" cy="230" r="280" fill="url(#f)"/><path fill="none" stroke="#e6a542" stroke-opacity=".45" stroke-width="3" d="M0 440Q400 280 800 440t800 0M0 470Q400 310 800 470t800 0"/><text x="10%" y="44%" fill="#ffe0a0" font-family="serif" font-size="76" font-weight="bold">MB66</text><text x="10%" y="59%" fill="#fff1d4" font-family="sans-serif" font-size="30">KHÁM PHÁ THẾ GIỚI GIẢI TRÍ</text><text x="10%" y="69%" fill="#f4c36d" font-family="sans-serif" font-size="20">Trải nghiệm đa dạng • Giao diện thân thiện • Chơi có trách nhiệm</text></svg>''')
(A/'card.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 390"><defs><linearGradient id="a"><stop stop-color="#341b20"/><stop offset="1" stop-color="#a43d22"/></linearGradient></defs><rect width="900" height="390" rx="20" fill="url(#a)"/><circle cx="700" cy="150" r="110" fill="#edae4e" opacity=".23"/><path d="M0 320Q200 180 450 320t450 0" fill="none" stroke="#efb85c" stroke-width="5" opacity=".6"/><text x="70" y="210" fill="#ffe0a0" font-size="62" font-family="serif">MB66 · GIẢI TRÍ</text></svg>''')
(A/'site.css').write_text('''*{box-sizing:border-box}body{margin:0;background:#f7f3ee;color:#342c29;font:17px/1.8 system-ui,sans-serif}a{color:#b82025}.article a{text-decoration:none}.article a:hover{text-decoration:none;color:#ffd27c}.top{position:sticky;top:0;z-index:1000;background:#fff;box-shadow:0 2px 8px #0002}.head{max-width:1200px;margin:auto;min-height:112px;padding:12px 22px;display:flex;align-items:center;justify-content:center;position:relative;gap:20px}.head-actions{position:absolute;right:22px;top:50%;transform:translateY(-50%);display:flex;gap:12px}.head-actions a{padding:10px 22px;border-radius:7px;background:#bd0808;color:#fff;text-decoration:none;font-weight:800;transition:transform .18s ease,filter .18s ease,box-shadow .18s ease}.head-actions a:hover{transform:translateY(-3px);filter:brightness(1.12);box-shadow:0 7px 16px #47130f44}.head-actions a:active{transform:translateY(1px) scale(.97);filter:brightness(.9)}.head-actions a:focus-visible{outline:3px solid #d93636;outline-offset:3px}.head-actions a:first-child{background:#07836f}.nav-bar{background:#d92c2c}.nav-bar .nav{max-width:1200px;margin:auto;min-height:58px;display:flex;align-items:center;justify-content:center;gap:24px;padding:8px 16px}.logo{display:inline-flex;align-items:center}.logo img{display:block;width:180px;height:56px;max-height:56px;object-fit:contain}.nav{display:flex;gap:18px;flex-wrap:wrap}.nav a{text-decoration:none;color:#fff;font-size:16px;font-weight:600;white-space:nowrap}.nav a:hover,.nav a[aria-current=page]{color:#ffd16c}.hero{width:100%;display:block;max-height:460px;object-fit:cover}.download-actions{width:min(80%,1080px);margin:18px auto 0;display:flex;justify-content:center;gap:18px}.download-actions a{display:block;max-width:240px}.download-actions a{transition:transform .18s ease,filter .18s ease,box-shadow .18s ease}.download-actions a:hover{transform:translateY(-4px);filter:brightness(1.1);box-shadow:0 8px 24px #d28d3d55}.download-actions a:active{transform:scale(.96);filter:brightness(.92)}.download-actions a:focus-visible{outline:3px solid #ffd27c;outline-offset:4px}.download-actions img{display:block;width:100%;height:auto;border-radius:10px}@media(max-width:760px){.download-actions{width:90%;gap:12px}.download-actions a{max-width:50%}}.wrap{width:min(80%,1080px);margin:36px auto 64px}.blog-card{margin:30px auto;max-width:900px;border:1px solid #e4c6af;border-radius:18px;overflow:hidden;background:linear-gradient(135deg,#fffdf9,#f2e7dc);box-shadow:0 14px 34px #552b1a20;transition:transform .2s ease,box-shadow .2s ease}.blog-card:hover{transform:translateY(-5px);box-shadow:0 20px 42px #552b1a30}.blog-card>a{display:grid;grid-template-columns:minmax(220px,38%) 1fr;align-items:center;gap:28px;color:inherit;text-decoration:none}.blog-card img{width:100%;height:100%;min-height:230px;object-fit:cover}.blog-card-copy{padding:24px 28px 24px 0}.blog-card h2{margin:0 0 12px;color:#a9161d;font-size:clamp(22px,3vw,30px);line-height:1.3}.blog-card p{color:#51443b}.blog-card .read-more{display:inline-block;margin-top:8px;padding:9px 17px;border-radius:24px;background:#b82025;color:#fff;font-weight:700}@media(max-width:760px){.blog-card>a{grid-template-columns:1fr;gap:0}.blog-card img{height:210px;min-height:0}.blog-card-copy{padding:18px 20px 22px}}.published{display:block;text-align:center;color:#796c62;font-size:14px;margin:8px 0 24px}.crumb{font-size:14px;color:#786d64;margin-bottom:20px}.crumb a{color:#b82025}.crumb a:hover{color:#8e151b}.article h1,.article h2,.article h3{color:#b82025;line-height:1.3}.article h1{font-size:clamp(30px,4vw,44px);text-align:center;color:#a9161d}.article h2{margin-top:34px}.article p{margin:16px 0}.article details.faq{margin:14px 0;border:1px solid #e1b8ad;border-radius:12px;background:#fffaf6;overflow:hidden}.article details.faq summary{cursor:pointer;list-style:none;padding:15px 48px 15px 18px;color:#a9161d;font-weight:700;position:relative}.article details.faq summary::-webkit-details-marker{display:none}.article details.faq summary:after{content:"+";position:absolute;right:18px;top:10px;color:#edb957;font-size:24px}.article details.faq[open] summary:after{content:"−"}.article details.faq>div{padding:0 18px 15px;border-top:1px solid #ead2c9;color:#342c29}.article details.faq p{margin:12px 0 0}.article figure{margin:28px auto;width:80%}.article figure img{display:block;width:100%;border-radius:14px;border:1px solid #9d6836}.article figcaption{font-size:13px;color:#75695f;text-align:center}.footer{background:#151719;border-top:3px solid #8e482a;padding:42px 10%}.copyright{text-align:center;color:#b9a995;border-top:1px solid #44312b;margin:28px auto 0;padding-top:16px;font-size:13px}.footgrid{max-width:1200px;margin:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:36px;text-align:center}.footgrid>section:nth-child(2){padding-left:22px}.contact-links{display:grid;grid-template-columns:repeat(2,minmax(110px,auto));gap:8px 18px;justify-content:center;text-align:left}.contact-links a{display:flex;align-items:center;gap:9px}.contact-icon{width:26px;height:26px;border-radius:50%;display:inline-grid;place-items:center;background:#432522;color:#f3c36b;font-size:11px;font-weight:800;border:1px solid #95643b}.footer-downloads{display:flex;justify-content:center;gap:10px;margin-top:14px}.footer-downloads a{padding:6px 14px;border-radius:20px;background:#762b1e;border:1px solid #c18a45;color:#ffe1a6;font-weight:700}.footer-downloads a:hover{background:#9a3c26}.footer h2{color:#f1bd63;font-size:18px}.footer h2.footer-lined{display:flex;align-items:center;justify-content:center;gap:18px;color:#d93636;font-size:24px;font-weight:500}.footgrid>section:nth-child(2) h2.footer-lined,.footgrid>section:last-child h2.footer-lined{color:#d93636}.footer h2.footer-lined:before,.footer h2.footer-lined:after{background:#d93636}.footer h2.footer-lined:before,.footer h2.footer-lined:after{content:"";height:2px;flex:1;background:#d93636;max-width:150px}.footer ul{list-style:none;padding:0}.footer a{text-decoration:none;color:#f1bd63}.footer a:hover{color:#ffd27c}.small{font-size:14px;color:#c7b9a8}.float-contact{position:fixed;top:50%;z-index:1100;display:grid;place-items:center;transform:translateY(-50%);transition:filter .2s ease,transform .2s ease}.float-contact:hover{filter:brightness(0) saturate(100%) invert(34%) sepia(93%) saturate(1934%) hue-rotate(193deg) brightness(96%);transform:translateY(-50%) scale(1.08)}.float-telegram{right:18px;width:54px;height:54px;border-radius:50%;background:#278bd2;color:white;box-shadow:0 4px 14px #132b3c55}.float-telegram svg{width:28px;height:28px;fill:currentColor}.float-banner{left:18px;max-width:94px;pointer-events:none}.float-banner img{display:block;width:94px;height:auto;filter:drop-shadow(0 4px 10px #0003)}@media(max-width:760px){.float-telegram{right:10px;width:48px;height:48px}.float-banner{left:10px;max-width:68px}.float-banner img{width:68px}}.toggle{display:none}@media(max-width:760px){.head{min-height:82px;justify-content:flex-start}.head .logo img{width:128px}.head-actions{right:12px;gap:6px}.head-actions a{padding:7px 10px;font-size:12px}.toggle{display:block;background:#bd0808;color:#fff;border:0;border-radius:5px;padding:8px 10px}.nav-bar .nav{display:none;width:100%;flex-direction:column;gap:4px;align-items:stretch}.nav-bar .nav.open{display:flex}.nav a{padding:6px 14px}.nav-bar{position:relative}.nav-bar .head-menu-toggle{display:block}.nav-bar .menu-inner{display:flex;justify-content:flex-end;padding:6px 12px}.wrap{width:90%;margin-top:24px}.article figure{width:96%}.footgrid{grid-template-columns:1fr;gap:10px}.contact-links{grid-template-columns:repeat(2,minmax(110px,auto))}.hero{min-height:190px}}''')
(A/'site.js').write_text("document.querySelector('.toggle')?.addEventListener('click',()=>{const n=document.querySelector('.nav');const o=n.classList.toggle('open');document.querySelector('.toggle').setAttribute('aria-expanded',o)})")
import re
from html import escape
from zipfile import ZipFile
import xml.etree.ElementTree as ET

def doc_headings(name):
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    with ZipFile(ROOT/'article'/(name+'.docx')) as z: root=ET.fromstring(z.read('word/document.xml'))
    result={}
    for p in root.findall('.//w:body/w:p',ns):
        st=p.find('./w:pPr/w:pStyle',ns)
        if st is None: continue
        style=st.get('{%s}val'%ns['w'],'')
        text=''.join(x.text or '' for x in p.findall('.//w:t',ns)).strip()
        if text and style.lower().startswith('heading'): result[text]=1 if style.lower()=='heading1' else 2
    return result

def body_h1(name):
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    with ZipFile(ROOT/'article'/(name+'.docx')) as z: root=ET.fromstring(z.read('word/document.xml'))
    active=False
    for p in root.findall('.//w:body/w:p',ns):
        text=''.join(x.text or '' for x in p.findall('.//w:t',ns)).strip()
        if not active:
            if '正文' in text and '----' in text: active=True
            continue
        st=p.find('./w:pPr/w:pStyle',ns)
        if st is not None and st.get('{%s}val'%ns['w'],'').lower()=='heading1' and text: return text
    return ''

def rich_body(name, seo_title):
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
    with ZipFile(ROOT/'article'/(name+'.docx')) as z:
        root=ET.fromstring(z.read('word/document.xml'))
        rels={}
        try:
            rr=ET.fromstring(z.read('word/_rels/document.xml.rels'))
            rels={x.get('Id'):x.get('Target') for x in rr}
        except KeyError: pass
    body=root.find('.//w:body',ns); active=False; out=[]; listtag=None
    def runtext(el):
        chunks=[]
        for child in el:
            tag=child.tag.split('}')[-1]
            if tag=='t': chunks.append(escape(child.text or ''))
            elif tag=='tab': chunks.append(' ')
            elif tag in ('br','cr'): chunks.append('<br>')
            elif tag=='hyperlink':
                rid=child.get('{%s}id'%ns['r']); href=rels.get(rid,'')
                txt=''.join(escape(x.text or '') for x in child.findall('.//w:t',ns))
                chunks.append(f'<a href="{escape(href,quote=True)}">{txt}</a>' if href else txt)
            elif tag=='r':
                txt=''.join(escape(x.text or '') for x in child.findall('.//w:t',ns))
                rp=child.find('./w:rPr',ns)
                if rp is not None:
                    if rp.find('./w/b',ns) is not None: txt='<strong>'+txt+'</strong>'
                    if rp.find('./w/i',ns) is not None: txt='<em>'+txt+'</em>'
                chunks.append(txt)
        return ''.join(chunks)
    def flush():
        nonlocal listtag
        if listtag: out.append(f'</{listtag}>'); listtag=None
    for el in list(body):
        tag=el.tag.split('}')[-1]
        if tag=='p':
            text=''.join(escape(x.text or '') for x in el.findall('.//w:t',ns)).strip()
            if not active:
                if '正文' in text and '----' in text: active=True
                continue
            if not text or text==seo_title: continue
            ppr=el.find('./w:pPr',ns); style=ppr.find('./w:pStyle',ns) if ppr is not None else None
            sv=style.get('{%s}val'%ns['w'],'').lower() if style is not None else ''
            content=runtext(el)
            if sv.startswith('heading'):
                flush(); level=sv.replace('heading','');
                if level=='1' and text==body_h1(name): continue
                level=level if level in ('1','2','3','4','5','6') else '2'; level='2' if level=='1' else level; out.append(f'<h{level}>{content}</h{level}>'); continue
            if ppr is not None and ppr.find('./w:numPr',ns) is not None:
                num=ppr.find('./w:numPr/w:numId',ns); fmt=''
                if num is not None:
                    # numbering format mapping is available in numbering.xml where possible
                    try:
                        with ZipFile(ROOT/'article'/(name+'.docx')) as z: nr=ET.fromstring(z.read('word/numbering.xml'))
                        nsid=num.get('{%s}val'%ns['w'])
                        aid=next((a.get('{%s}abstractNumId'%ns['w']) for a in nr.findall('./w:num',ns) if a.get('{%s}numId'%ns['w'])==nsid),'')
                        abstract=next((a for a in nr.findall('./w:abstractNum',ns) if a.get('{%s}abstractNumId'%ns['w'])==aid),None)
                        fmt=abstract.find('.//w:numFmt',ns).get('{%s}val'%ns['w'],'') if abstract is not None and abstract.find('.//w:numFmt',ns) is not None else ''
                    except Exception: pass
                want='ol' if fmt in ('decimal','lowerLetter','upperLetter','lowerRoman','upperRoman') else 'ul'
                if listtag!=want: flush(); listtag=want; out.append(f'<{want}>')
                out.append(f'<li>{content}</li>'); continue
            flush()
            if 'quote' in sv or '引用' in sv.lower(): out.append(f'<blockquote><p>{content}</p></blockquote>')
            else: out.append(f'<p>{content}</p>')
        elif tag=='tbl' and active:
            flush(); out.append('<table><tbody>')
            for tr in el.findall('./w:tr',ns):
                out.append('<tr>')
                for tc in tr.findall('./w:tc',ns):
                    cell=' '.join(''.join(escape(x.text or '') for x in p.findall('.//w:t',ns)) for p in tc.findall('./w:p',ns))
                    out.append('<td>'+cell+'</td>')
                out.append('</tr>')
            out.append('</tbody></table>')
    flush(); return ''.join(out)

def parse_doc(name):
    lines=(ROOT/'article'/(name+'.txt')).read_text(encoding='utf8').splitlines()
    # metadata
    title=''; description=''; body=[]; images=[]; in_body=False
    for i,line in enumerate(lines):
        if '3、title' in line and i+1<len(lines): title=lines[i+1].strip()
        if '4、description' in line and i+1<len(lines): description=lines[i+1].strip()
        if '正文' in line and '----' in line: in_body=True; continue
        if in_body: body.append(line.strip())
        if ('主题' in line or '主题（' in line) and i+2<len(lines):
            # image blocks are parsed separately below
            pass
    # DOCX image metadata may be row-oriented or column-oriented; read each labeled column, then pair by index.
    pre=lines[:next((i for i,x in enumerate(lines) if '正文' in x and '----' in x),len(lines))]
    def column(labels):
        out=[]; active=False
        for row in pre:
            t=row.strip()
            if any(re.fullmatch(label+r'[：:]?',t,re.I) for label in labels): active=True; continue
            if active:
                if not t or t in ('项目','内容','字符数','位置','放置位置','主题','主题（图注）','主题（55–60）','Title','ALT','文件名','图片名称'): continue
                if '建议位置' in t or re.match(r'^(图片|图)\s*\d',t):
                    active=False; continue
                if re.match(r'^\d+\s*$',t): continue
                out.append(t)
        return out
    placements=[re.sub(r'^建议位置[：:]\s*','',x.strip()) for x in pre if '建议位置' in x]
    subjects=column([r'主题(?:（[^）]*）)?']); titles=column([r'Title']); alts=column([r'ALT']); files=column([r'文件名',r'图片名称',r'名称'])
    for i,placement in enumerate(placements):
        images.append((alts[i] if i<len(alts) else '',titles[i] if i<len(titles) else '',subjects[i] if i<len(subjects) else '',files[i] if i<len(files) else '',placement))
    if not any(x[3] for x in images):
        images=[]
        starts=[i for i,x in enumerate(pre) if '建议位置' in x]
        for si,start in enumerate(starts):
            end=starts[si+1] if si+1<len(starts) else len(pre); block=pre[start+1:end]
            vals=[x.strip() for x in block if x.strip() and x.strip() not in ('项目','内容','字符数','主题（字符数）','Title（字符数）','ALT（字符数）','文件名','位置') and not re.match(r'^\d+\s*$',x.strip())]
            if len(vals)>=4: images.append((vals[2],vals[1],vals[0],vals[3],re.sub(r'^建议位置[：:]\s*','',pre[start]).strip()))
    return title,description,body,images

for filename,slug,label,_ in pages:
    key=slug or 'mb66'; title,desc,lines,images=parse_doc(key); visible_h1=body_h1(key) or label
    title=title or label+' MB66'; desc=desc or title
    canonical=base+('/' if not slug else '/'+slug+('/' if slug=='lien-he' else ''))
    pubdate=PUBLISH_DATES.get(slug,'2026-03-30'); pubtime=pubdate+'T00:00:00+07:00'
    navhtml=''.join(f'<a href="{base+("/"+s if s else "/")}"'+(' aria-current="page"' if key==s or (not key and not s) else '')+f'>{escape(n)}</a>' for _,s,n,_ in nav)
    foothtml=''.join(f'<li><a href="{base+("/"+s if s else "/")}">{n}</a></li>' for _,s,n,_ in footer)
    crumb='' if not slug else f'<div class="crumb"><a href="index.html">MB66</a> › {escape(label)}</div>'
    content=rich_body(key,title)
    images=[item for item in images if item[4].strip() not in ('建议位置','位置')]
    for image_index,(alt,imtitle,subject,imagefile,placement) in enumerate(images[:3]):
        image_match=re.search(r'[A-Za-z0-9_-]+\.(?:webp|png|jpg|jpeg|svg)',imagefile or '',re.I)
        imagefile=image_match.group(0) if image_match else ''
        candidates=IMAGE_MAP.get(key,[])
        if image_index < len(candidates): imagefile=candidates[image_index]
        elif not imagefile or not (A/imagefile).is_file(): imagefile=''
        if not imagefile or not (A/imagefile).is_file():
            print(f"IMAGE FILE MISSING: {filename}: {placement}: {imagefile}")
            continue
        alt=alt or subject or f'Ảnh minh họa {label} MB66'; imtitle=imtitle or subject or f'{label} – MB66'; subject=subject or f'Nội dung hình ảnh cho {label} MB66'
        fig=f'<figure><img src="assets/{escape(imagefile,quote=True)}" alt="{escape(alt,quote=True)}" title="{escape(imtitle,quote=True)}" subject="{escape(subject,quote=True)}"><figcaption>{escape(subject)}</figcaption></figure>'
        target=re.search(r'【([^】]+)】',placement)
        if target:
            heading=target.group(1).strip()
            pattern=r'(<h2(?:\s[^>]*)?>)(.*?)(</h2>)'
            found=[False]
            def insert_after_heading(m):
                plain=re.sub(r'<[^>]+>','',m.group(2))
                if not found[0] and heading.casefold() in plain.casefold():
                    found[0]=True; return m.group(0)+fig
                return m.group(0)
            content=re.sub(pattern,insert_after_heading,content,flags=re.I|re.S)
            if not found[0]: print(f"IMAGE POSITION NOT MATCHED: {filename}: {heading}")
        elif '引言' in placement:
            # Put it after the second introductory paragraph exactly.
            matches=list(re.finditer(r'</p>',content,re.I))
            if len(matches)>=2:
                m=matches[1]; content=content[:m.end()]+fig+content[m.end():]
            else: print(f"IMAGE INTRO POSITION NOT FOUND: {filename}")
        else: print(f"IMAGE POSITION UNKNOWN: {filename}: {placement}")
    faq_schema=''; pairs=[]
    # Only convert Q&A inside each document's explicit FAQ section; preserve its heading.
    faq_start=re.search(r'<h[2-6][^>]*>[^<]*(?:Câu Hỏi Thường Gặp|Câu hỏi thường gặp)[^<]*</h[2-6]>',content,re.I)
    if faq_start:
        after=content[faq_start.end():]
        next_heading=re.search(r'<h2[^>]*>',after,re.I)
        faq_end=faq_start.end()+(next_heading.start() if next_heading else len(after))
        section=content[faq_start.end():faq_end]
        qpat=re.compile(r'<h([3-6])>(.*?)</h\1>\s*<p>(.*?)</p>|<p>([^<]{3,180}\?)</p>\s*<p>(.*?)</p>',re.S|re.I)
        def convert(m):
            if m.group(1): level,q,a=m.group(1),m.group(2),m.group(3); heading=f'<h{level}>{q}</h{level}>'
            else: level,q,a='0',m.group(4),m.group(5); heading=''
            qtext=re.sub(r'<[^>]+>','',q).strip(); atext=re.sub(r'<[^>]+>','',a).strip()
            pairs.append({'@type':'Question','name':qtext,'acceptedAnswer':{'@type':'Answer','text':atext}})
            return f'<details class="faq"><summary>{q}</summary><div><p>{a}</p></div></details>'
        section=qpat.sub(convert,section); content=content[:faq_start.end()]+section+content[faq_end:]
    if pairs:
        import json
        faq_schema='<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'FAQPage','mainEntity':pairs},ensure_ascii=False)+'</script>'
    featured=(IMAGE_MAP.get(key) or ['benner.webp'])[0]
    if not (A/featured).is_file(): featured='benner.webp'
    apk_url='https://app.adjust.com/1y6wcysf?redirect=https%3A%2F%2Fvn68casino.com%2Fapp%2Fapk%2FVN68-release.apk'; ios_url='https://vn68casino.com/app/h5/lp.html'
    html=f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(desc,quote=True)}"><meta property="og:locale" content="vi_VN"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:site_name" content="MB66"><meta property="article:published_time" content="{pubtime}"><meta property="article:modified_time" content="{pubtime}"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(desc,quote=True)}"><meta property="og:image" content="{base}/assets/{featured}"><meta property="og:image:secure_url" content="{base}/assets/{featured}"><meta property="og:image:alt" content="Ảnh đại diện {escape(visible_h1,quote=True)}"><meta property="og:image:type" content="image/webp"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title,quote=True)}"><meta name="twitter:description" content="{escape(desc,quote=True)}"><meta name="twitter:image" content="{base}/assets/{featured}"><meta name="robots" content="index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large"><link rel="canonical" href="{canonical}"><link rel="icon" type="image/webp" href="assets/favicon-48x48.webp"><link rel="preload" as="image" href="assets/benner.webp" fetchpriority="high"><link rel="stylesheet" href="assets/site.css"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{escape(visible_h1,quote=True)}","datePublished":"{pubtime}","dateModified":"{pubtime}","image":"{base}/assets/{featured}","mainEntityOfPage":"{canonical}"}}</script>{faq_schema}</head><body><header class="top"><div class="head"><a class="logo" href="/" aria-label="MB66 Trang chủ"><img src="assets/mb66-logo.webp" alt="Logo thương hiệu MB66" title="MB66" subject="Logo website MB66" width="180" height="68"></a><div class="head-actions"><a href="{ios_url}"><strong>iOS</strong></a><a href="{apk_url}"><strong>APK</strong></a></div></div><div class="nav-bar"><div class="menu-inner"><button class="toggle head-menu-toggle" aria-expanded="false" aria-controls="main-nav">☰ MENU</button></div><nav class="nav" id="main-nav" aria-label="Menu chính">{navhtml}</nav></div></header><a class="float-contact float-telegram" href="https://t.me/vn123apps" aria-label="Liên hệ MB66 qua Telegram" title="Telegram MB66"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21.5 3.2 18.3 20c-.2 1.2-.9 1.5-1.8.9l-5-3.7-2.4 2.3c-.3.3-.5.5-1 .5l.4-5.1 9.3-8.4c.4-.4-.1-.6-.6-.2L5.7 13.6.8 12c-1.1-.3-1.1-1.1.2-1.6L20 3c.9-.3 1.7.2 1.5 1.2Z"/></svg></a>{'<img class="hero" src="assets/benner.webp" alt="Banner giới thiệu nền tảng giải trí MB66" title="MB66 – Thông tin giải trí trực tuyến" subject="Banner thương hiệu MB66 dành cho người dùng Việt Nam" fetchpriority="high"><section class="download-actions" aria-label="Tải ứng dụng MB66"><a href="https://app.adjust.com/1y6wcysf?redirect=https%3A%2F%2Fvn68casino.com%2Fapp%2Fapk%2FVN68-release.apk"><img src="assets/download-apk.webp" alt="Tải ứng dụng Android APK" title="Tải ứng dụng Android APK" subject="Liên kết tải ứng dụng Android"></a><a href="https://vn68casino.com/app/h5/lp.html"><img src="assets/download-ios.webp" alt="Mở ứng dụng MB66 trên iPhone" title="Mở ứng dụng trên iPhone" subject="Liên kết truy cập ứng dụng iOS"></a></section>' if not slug else ''}<main class="wrap">{crumb}<article class="article"><h1>{escape(visible_h1)}</h1>{content}</article></main><footer class="footer"><div class="footgrid"><section><h2><img src="assets/mb66-logo.webp" alt="Logo thương hiệu MB66" title="MB66" subject="Logo website MB66" width="132" height="48"></h2><p class="small">MB66 là nền tảng cung cấp thông tin về thương hiệu, các danh mục trò chơi và hướng dẫn sử dụng dành cho người dùng. Website tổng hợp nội dung về Game Bài, Nổ Hũ, Bắn Cá, Xổ Số, chương trình khuyến mãi và ứng dụng MB66. Ngoài ra, người dùng có thể tìm hiểu các điều khoản sử dụng, chính sách liên quan và câu hỏi thường gặp để chủ động hơn trong quá trình tìm hiểu và trải nghiệm.</p></section><section><h2 class="footer-lined">MENU</h2><ul>{foothtml}</ul><div class="footer-downloads"><a href="{ios_url}">iOS</a><a href="{apk_url}">APK</a></div></section><section><h2 class="footer-lined">LIÊN HỆ</h2><p class="small">Địa chỉ: Đ. Nguyễn Văn Linh, Tân Phong, Hồ Chí Minh, Việt Nam</p><div class="contact-links"><a href="https://www.youtube.com/@mg66game"><span class="contact-icon">▶</span>YouTube</a><a href="https://x.com/gamemb66"><span class="contact-icon">X</span>X</a><a href="https://www.instagram.com/gamemb66/"><span class="contact-icon">◎</span>Instagram</a><a href="https://www.tiktok.com/@gamemb66"><span class="contact-icon">♪</span>TikTok</a><a href="https://www.tumblr.com/blog/gamemb66"><span class="contact-icon">t</span>Tumblr</a><a href="https://www.twitch.tv/mb66game/"><span class="contact-icon">T</span>Twitch</a></div></section></div><div class="copyright">© 2026 Bản Quyền Thuộc Về MB66</div></footer><script src="assets/site.js" defer></script></body></html>"""
    (ROOT/filename).write_text(html,encoding='utf8')
urls='\n'.join(f'  <url><loc>{base+ ("/" if not s else "/"+s+("/" if s=="lien-he" else ""))}</loc></url>' for _,s,_,_ in pages)
urls += f'\n  <url><loc>{base}/blog</loc></url>'
urls += f'\n  <url><loc>{base}/dang-ky-mb66</loc></url>'
(ROOT/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
(ROOT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
(ROOT/'404.html').write_text('''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, follow"><title>Không Tìm Thấy Trang | MB66</title><meta name="description" content="Trang bạn đang tìm không tồn tại hoặc đã được di chuyển. Quay lại trang chủ MB66 để tiếp tục tìm hiểu."><link rel="icon" type="image/webp" href="/assets/favicon-48x48.webp"><link rel="stylesheet" href="/assets/site.css"></head><body><main class="not-found"><div class="not-found-inner"><a href="/" aria-label="MB66 Trang Chủ"><img src="/assets/mb66-logo.webp" alt="Logo MB66" title="MB66"></a><h1>404</h1><p>Không tìm thấy trang bạn đang tìm. Trang có thể đã được chuyển hoặc không còn tồn tại.</p><a href="/">Về Trang Chủ MB66</a></div></main></body></html>''',encoding='utf8')
(ROOT/'_redirects').write_text('''/game-bai-mb66/ /game-bai 301!\n/no-hu-mb66/ /no-hu 301!\n/ban-ca-mb66/ /ban-ca 301!\n/xo-so-mb66/ /xo-so 301!\n/cau-hoi-thuong-gap/ /cau-hoi-thuong-gap 301!\n/cau-hoi-thuong-gap /chinh-sach-bao-mat.html 200\n/chinh-sach-bao-mat /cau-hoi-thuong-gap 301!\n/chinh-sach-bao-mat.html /cau-hoi-thuong-gap 301!\n/* /404.html 404\n''',encoding='utf8')

# Blog listing page (Hướng Dẫn), with the first authored article card.
_template=(ROOT/'tai-app-mb66.html').read_text(encoding='utf8')
_listing=_template.replace('<title>'+''+'Tải App MB66</title>','<title>Hướng Dẫn MB66 | Blog</title>')
_listing=_listing.replace('<link rel="canonical" href="https://gamemb66.co.com/tai-app-mb66">','<link rel="canonical" href="https://gamemb66.co.com/blog">').replace('<meta property="og:url" content="https://gamemb66.co.com/tai-app-mb66">','<meta property="og:url" content="https://gamemb66.co.com/blog">')
_listing=_listing.replace(' › Tải App MB66</div>', ' › Blog</div>').replace('<h1>Hướng Dẫn MB66</h1>', '<h1>Blog</h1>')
_listing=_listing.replace('href="https://gamemb66.co.com/tai-app-mb66" aria-current="page"', 'href="https://gamemb66.co.com/tai-app-mb66"').replace('href="https://gamemb66.co.com/blog">Blog</a>', 'href="https://gamemb66.co.com/blog" aria-current="page">Blog</a>')
_listing=_listing.replace('<h1>Tải App MB66', '<h1>Hướng Dẫn MB66')
_listing=re.sub(r'<article class="article">.*?</article>', '<article class="article"><h1>Blog</h1><section class="blog-card"><a href="https://gamemb66.co.com/dang-ky-mb66"><img src="assets/dang-ky-mb66-nut-dang-ky.webp" alt="Nút Đăng ký trên giao diện truy cập khi bắt đầu Đăng Ký MB66" title="Đăng Ký MB66: Vị Trí Nút Đăng Ký Trên Giao Diện Truy Cập" subject="Ảnh đại diện bài viết hướng dẫn đăng ký MB66"><div class="blog-card-copy"><h2>Đăng Ký MB66: Chuẩn Bị Gì Và Làm Theo Bước Nào Cho Đúng?</h2><p>Tìm hiểu các bước tham khảo, cách xử lý lỗi mã xác thực và lưu ý bảo mật khi tìm hiểu quy trình đăng ký MB66.</p><span class="read-more">Đọc bài viết →</span></div></a></section></article>', _listing, count=1, flags=re.S)
(ROOT/'blog.html').write_text(_listing,encoding='utf8')
# Place registration article illustrations at the exact DOCX-specified sections.
_registration=(ROOT/'dang-ky-mb66.html').read_text(encoding='utf8')
_specs=[
('dang-ky-mb66-nut-dang-ky.webp','Nút Đăng ký trên giao diện truy cập khi bắt đầu Đăng Ký MB66','Bước 1 Đăng Ký MB66: Tìm Nút Đăng Ký Ở Góc Phải Phía Trên','Đăng Ký MB66: Vị Trí Nút Đăng Ký Trên Giao Diện Truy Cập'),
('dang-ky-mb66-bieu-mau-thong-tin.webp','Biểu mẫu Đăng Ký MB66 với họ tên, số điện thoại và email','Bước 2 Đăng Ký MB66: Điền Họ Tên, Số Điện Thoại Và Email','Đăng Ký MB66: Các Mục Cần Điền Trên Biểu Mẫu Tạo Tài Khoản'),
('dang-ky-mb66-nhap-ma-xac-thuc.webp','Màn hình nhập mã xác thực qua SMS để hoàn tất Đăng Ký MB66','Bước 3 Đăng Ký MB66: Nhập Mã Xác Thực Và Giữ Kín Mã OTP','Đăng Ký MB66: Màn Hình Nhập Mã Xác Thực Gửi Qua SMS/Email')]
# Remove previously injected figures to make rebuilds idempotent.
_registration=re.sub(r'<figure><img src="assets/dang-ky-mb66-[^"]+".*?</figure>','',_registration,flags=re.S)
_figs=[]
for _file,_alt,_title,_subject in _specs:
    _figs.append(f'<figure><img src="assets/{_file}" alt="{_alt}" title="{_title}" subject="{_subject}"><figcaption>{_subject}</figcaption></figure>')
# Image 1 follows the two introductory paragraphs before the first article section.
_intro_end=list(re.finditer(r'</p>',_registration))
if len(_intro_end)>=2:
    _m=_intro_end[1]; _registration=_registration[:_m.end()]+_figs[0]+_registration[_m.end():]
# Image 2 follows the specified H2 heading.
_registration=re.sub(r'(<h2>Hướng Dẫn Đăng Ký MB66 Từng Bước</h2>)',r'\1'+_figs[1],_registration,count=1)
# Image 3 follows the specified safety H2 heading.
_registration=re.sub(r'(<h2>Lưu Ý An Toàn Khi Đăng Ký MB66: Nhận Biết Trang Giả Và Bảo Vệ OTP</h2>)',r'\1'+_figs[2],_registration,count=1)
(ROOT/'dang-ky-mb66.html').write_text(_registration,encoding='utf8')

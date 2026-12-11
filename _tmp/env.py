import pymupdf
p=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'
d=pymupdf.open(p); pg=d[0]
raw=pg.get_text('rawdict')
for b in raw['blocks']:
    for l in b.get('lines',[]):
        for s in l['spans']:
            if 'Ren' in s['text'] or 'Sun' in s['text'] or '(□)' in s['text'] or 'Wing' in s['font']:
                print(repr(s['text']), '|', s['font'], '| size',round(s['size'],1))
                for c in s['chars'][:40]:
                    if ord(c['c'])>127 or c['c'] in '*(':
                        print('    char',repr(c['c']),hex(ord(c['c'])))

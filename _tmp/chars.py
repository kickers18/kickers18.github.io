import pymupdf
p=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'
d=pymupdf.open(p); pg=d[0]
raw=pg.get_text('rawdict')
for b in raw['blocks']:
    for l in b.get('lines',[]):
        if l['bbox'][1]<205 or l['bbox'][3]>221: continue
        print('LINE bbox',[round(x,1) for x in l['bbox']])
        for s in l['spans']:
            for c in s['chars']:
                if c['origin'][0]>380:
                    print(f"  {repr(c['c'])} x={c['origin'][0]:.2f} y={c['origin'][1]:.2f} bbox={[round(x,1) for x in c['bbox']]} font={s['font']}")

import pymupdf, os
base=r'D:/20-人才申报/0-科研成果库/1-论文'
files=['2026-ChinaMM会议-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文.pdf',
       '2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf']
def btext(b):
    out=[]
    for l in b.get('lines',[]):
        out.append(''.join(s.get('text','') for s in l.get('spans',[])))
    return ' '.join(out)
for f in files:
    p=os.path.join(base,f); d=pymupdf.open(p)
    print('=====',f[:60])
    print('页数',d.page_count,'尺寸',d[0].rect)
    for i in [0,1,d.page_count-1]:
        pg=d[i]; W,H=pg.rect.width,pg.rect.height
        blocks=[b for b in pg.get_text('dict')['blocks'] if b['type']==0]
        top=[btext(b) for b in blocks if b['bbox'][1]<75]
        bot=[btext(b) for b in blocks if b['bbox'][3]>H-75]
        print(f'  p{i+1} 顶部<75:', ' || '.join(top)[:110])
        print(f'  p{i+1} 底部>{H-75:.0f}:', ' || '.join(bot)[:110])
    print('  字体:', sorted({x[3] for x in d[0].get_fonts()}))
    print('  元数据:', {k:v for k,v in d.metadata.items() if v})

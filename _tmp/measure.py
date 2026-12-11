import pymupdf, os
base=r'D:/20-人才申报/0-科研成果库/1-论文'
f='2026-ChinaMM会议-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文.pdf'
d=pymupdf.open(os.path.join(base,f)); pg=d[0]
print('页面',pg.rect)
for b in pg.get_text('dict')['blocks'][:8]:
    if b['type']!=0: continue
    t=' '.join(''.join(s['text'] for s in l['spans']) for l in b['lines'])[:80]
    sizes=[s['size'] for l in b['lines'] for s in l['spans']]
    print(f"bbox=({b['bbox'][0]:.1f},{b['bbox'][1]:.1f},{b['bbox'][2]:.1f},{b['bbox'][3]:.1f}) size={max(sizes):.1f} :: {t}")
print('--- 图像块 ---')
for b in pg.get_text('dict')['blocks']:
    if b['type']==1: print('img bbox',[round(x,1) for x in b['bbox']])
print('--- 首页底部 y>640 块 ---')
for b in pg.get_text('dict')['blocks']:
    if b['type']==0 and b['bbox'][3]>640:
        t=' '.join(''.join(s['text'] for s in l['spans']) for l in b['lines'])[:60]
        print(f"bbox=({b['bbox'][1]:.1f},{b['bbox'][3]:.1f}) :: {t}")

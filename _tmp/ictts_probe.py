import pymupdf, os
p=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'
d=pymupdf.open(p)
for i in range(d.page_count):
    pg=d[i]; H=pg.rect.height
    bl=[b for b in pg.get_text('dict')['blocks'] if b['type']==0]
    ys=[b['bbox'][1] for b in bl]; ye=[b['bbox'][3] for b in bl]
    xs=[b['bbox'][0] for b in bl]; xe=[b['bbox'][2] for b in bl]
    print(f'p{i+1}: 页 {pg.rect.width:.0f}x{H:.0f} 文本 y {min(ys):.1f}-{max(ye):.1f} x {min(xs):.1f}-{max(xe):.1f} 块{len(bl)}')
print('--- p1 前3块 ---')
for b in d[0].get_text('dict')['blocks'][:3]:
    if b['type']==0:
        print(f"[{b['bbox'][1]:.1f}-{b['bbox'][3]:.1f}]", ' '.join(''.join(s['text'] for s in l['spans']) for l in b['lines'])[:70])
print('字体详情:', [(f[3],f[4],f[1]) for f in d[0].get_fonts(full=True)][:6])

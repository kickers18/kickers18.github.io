import pymupdf
p=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention-正式版.pdf'
d=pymupdf.open(p)
print('页数',d.page_count)
for i in [0,1,7]:
    d[i].get_pixmap(dpi=110).save(f'new_ictts_p{i+1}.png')
    pg=d[i]
    bl=[b for b in pg.get_text('dict')['blocks'] if b['type']==0]
    top=[b for b in bl if b['bbox'][1]<110]
    bot=[b for b in bl if b['bbox'][3]>780]
    def t(bs): return ' | '.join(''.join(s['text'] for s in l['spans']) for b in bs for l in b['lines'])
    print(f'p{i+1} 顶部:',t(top),'|| 底部:',t(bot))

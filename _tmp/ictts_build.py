import pymupdf, os
src=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'
dst=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention-正式版.pdf'
doc=pymupdf.open(src)
font_reg=pymupdf.Font(fontfile=r'C:/Windows/Fonts/times.ttf')
print('字体名',font_reg.name)
HEADER='ICTTS 2026, Hong Kong, China, August 14–16, 2026'
for i,pg in enumerate(doc):
    W,H=pg.rect.width,pg.rect.height
    tw=pymupdf.TextWriter(pg.rect)
    # 页眉（左侧，与正文左边界对齐）
    tw.append((124.7, 100), HEADER, font=font_reg, fontsize=8)
    # 页码居中
    num=str(i+1)
    w=font_reg.text_length(num,fontsize=9)
    tw.append(((W-w)/2, 795), num, font=font_reg, fontsize=9)
    tw.write_text(pg, color=(0,0,0))
doc.set_metadata({
 'title':'SIGNet: Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention',
 'author':'Yuhang Chen, Liyong Zheng, Ruyi Fu, Qinpei Liu, Wenqi Ren, Jie Sun',
 'subject':'The 12th International Conference on Traffic & Transportation Studies (ICTTS 2026)',
 'keywords':'trajectory reconstruction, multi-agent interaction, graph attention',
 'creator':'ICTTS 2026 camera-ready',
 'producer':doc.metadata.get('producer',''),
})
doc.save(dst,garbage=4,deflate=True)
print('已保存',dst, os.path.getsize(dst)//1024,'KB')

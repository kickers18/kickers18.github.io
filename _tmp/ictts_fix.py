import pymupdf, os
src=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'
dst=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention-正式版.pdf'
doc=pymupdf.open(src)
f_reg=pymupdf.Font(fontfile=r'C:/Windows/Fonts/times.ttf')
f_it=pymupdf.Font(fontfile=r'C:/Windows/Fonts/timesi.ttf')
HEADER='ICTTS 2026, Hong Kong, China, August 14\u201316, 2026'
pg1=doc[0]
# 1) 清除两个 Wingdings 空心方框（通讯作者标记）
for x0,x1 in [(401.5,408.5),(450.0,457.0)]:
    pg1.add_redact_annot(pymupdf.Rect(x0,206.5,x1,219.5),fill=(1,1,1))
pg1.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
# 2) 在清除位置重写 * 上标
for x in (404.9,453.5):
    tw=pymupdf.TextWriter(pg1.rect)
    tw.append((x-1.0,214.0),'*',font=f_reg,fontsize=7)
    tw.write_text(pg1,color=(0,0,0))
# 3) 单位行下方补通讯作者说明
tw=pymupdf.TextWriter(pg1.rect)
note='* Corresponding author'
w=f_reg.text_length(note,fontsize=8)
tw.append(((595.32-w)/2,290),note,font=f_reg,fontsize=8)
tw.write_text(pg1,color=(0,0,0))
# 4) 全部页加页眉与页码
for i,pg in enumerate(doc):
    W,H=pg.rect.width,pg.rect.height
    tw=pymupdf.TextWriter(pg.rect)
    tw.append((124.7,100),HEADER,font=f_reg,fontsize=8)
    num=str(i+1); w=f_reg.text_length(num,fontsize=9)
    tw.append(((W-w)/2,795),num,font=f_reg,fontsize=9)
    tw.write_text(pg,color=(0,0,0))
doc.set_metadata({
 'title':'SIGNet: Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention',
 'author':'Yuhang Chen, Liyong Zheng, Ruyi Fu, Qinpei Liu, Wenqi Ren, Jie Sun',
 'subject':'The 12th International Conference on Traffic & Transportation Studies (ICTTS 2026)',
 'keywords':'trajectory reconstruction, multi-agent interaction, graph attention',
 'creator':'ICTTS 2026 camera-ready',
})
doc.save(dst,garbage=4,deflate=True)
print('saved',os.path.getsize(dst)//1024,'KB')
d2=pymupdf.open(dst)
print('页数',d2.page_count)
d2[0].get_pixmap(dpi=130).save('fix_p1.png')

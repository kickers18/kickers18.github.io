import pymupdf, os
src=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'
dst=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention-正式版.pdf'
doc=pymupdf.open(src)
f=pymupdf.Font(fontfile=r'C:/Windows/Fonts/times.ttf')
HEADER='ICTTS 2026, Hong Kong, China, August 14\u201316, 2026'
pg1=doc[0]
# 精准清除两处 "(□)"（保留上标数字）
for x0,x1 in [(404.95,411.65),(453.55,460.25)]:
    pg1.add_redact_annot(pymupdf.Rect(x0,206.0,x1,216.0),fill=(1,1,1))
pg1.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
# 在紧跟机构编号处补 *（通讯作者）
for x in (406.6,455.2):
    tw=pymupdf.TextWriter(pg1.rect)
    tw.append((x,213.6),'*',font=f,fontsize=7)
    tw.write_text(pg1,color=(0,0,0))
# 通讯作者说明
tw=pymupdf.TextWriter(pg1.rect)
note='* Corresponding author'
w=f.text_length(note,fontsize=8)
tw.append(((595.32-w)/2,287),note,font=f,fontsize=8)
tw.write_text(pg1,color=(0,0,0))
# 页眉 + 页码
for i,pg in enumerate(doc):
    W=pg.rect.width
    tw=pymupdf.TextWriter(pg.rect)
    tw.append((124.7,100),HEADER,font=f,fontsize=8)
    num=str(i+1); wn=f.text_length(num,fontsize=9)
    tw.append(((W-wn)/2,795),num,font=f,fontsize=9)
    tw.write_text(pg,color=(0,0,0))
doc.set_metadata({'title':'SIGNet: Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention',
 'author':'Yuhang Chen, Liyong Zheng, Ruyi Fu, Qinpei Liu, Wenqi Ren, Jie Sun',
 'subject':'The 12th International Conference on Traffic & Transportation Studies (ICTTS 2026), Hong Kong, China, August 14-16, 2026',
 'keywords':'trajectory reconstruction, multi-agent interaction, graph attention',
 'creator':'ICTTS 2026 camera-ready'})
doc.save(dst,garbage=4,deflate=True)
print('ok',os.path.getsize(dst)//1024,'KB')
d=pymupdf.open(dst)
pg=d[0]
for b in pg.get_text('dict')['blocks']:
    if b['type']==0 and 200<b['bbox'][1]<300:
        for l in b['lines']:
            print(f"y={l['bbox'][1]:.0f} :: "+''.join(s['text'] for s in l['spans'])[:70])
pg.get_pixmap(dpi=140,clip=pymupdf.Rect(110,60,500,310)).save('fix2_top.png')

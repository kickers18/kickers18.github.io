import pymupdf, os
src=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ChinaMM会议-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文.pdf'
dst=r'D:/20-人才申报/0-科研成果库/1-论文/2026-ChinaMM会议-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文-正式版.pdf'
doc=pymupdf.open(src)
f=pymupdf.Font(fontfile=r'C:/Windows/Fonts/times.ttf')
pg=doc[0]
W=612.0
AUTH=[('Wenqi Ren','1'),('Wenming Tan','1'),('Zhanhong Lu','1'),('Ye Ren','1'),
      ('Xingfan Shang','2'),('Qiwei Ma','2'),('Jiawei Wang','2'),('Da Cao','2*')]
FS=10.0; SS=6.5; SEP=', '
# 先算总宽实现居中
total=0.0
for i,(n,s) in enumerate(AUTH):
    total+=f.text_length(n,fontsize=FS)+f.text_length(s,fontsize=SS)
    if i<len(AUTH)-1: total+=f.text_length(SEP,fontsize=FS)
x=(W-total)/2
tw=pymupdf.TextWriter(pg.rect)
for i,(n,s) in enumerate(AUTH):
    tw.append((x,116),n,font=f,fontsize=FS)
    x+=f.text_length(n,fontsize=FS)
    tw.append((x,113.5),s,font=f,fontsize=SS)
    x+=f.text_length(s,fontsize=SS)
    if i<len(AUTH)-1:
        tw.append((x,116),SEP,font=f,fontsize=FS)
        x+=f.text_length(SEP,fontsize=FS)
tw.write_text(pg,color=(0,0,0))
# 两条单位，居中
UNITS=['1  Hikvision Research Institute, Hangzhou Hikvision Digital Technology Co. Ltd., Hangzhou, China',
       '2  Hunan University, Changsha, China']
for y,u in zip([127.0,134.5],UNITS):
    w=f.text_length(u,fontsize=7)
    tw=pymupdf.TextWriter(pg.rect)
    tw.append(((W-w)/2,y),u,font=f,fontsize=7)
    tw.write_text(pg,color=(0,0,0))
# 通讯作者脚注（页面左下，正文下方空白处）
tw=pymupdf.TextWriter(pg.rect)
tw.append((49.0,762),'* Corresponding author',font=f,fontsize=7)
tw.write_text(pg,color=(0,0,0))
doc.set_metadata({'title':'Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization',
 'author':'Wenqi Ren, Wenming Tan, Zhanhong Lu, Ye Ren, Xingfan Shang, Qiwei Ma, Jiawei Wang, Da Cao',
 'subject':'2026 China Multimedia Conference (ChinaMM 2026)',
 'keywords':'Tool Calling, Data Synthesis, Cross-modal Learning, Zero-Shot Generalization',
 'creator':'ChinaMM 2026 camera-ready'})
doc.save(dst,garbage=4,deflate=True)
print('saved',os.path.getsize(dst)//1024,'KB','页数',doc.page_count)
d=pymupdf.open(dst)
d[0].get_pixmap(dpi=140,clip=pymupdf.Rect(40,55,580,160)).save('cm_top.png')

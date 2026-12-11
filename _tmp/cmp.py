import pymupdf, os, hashlib
pairs=[(r'D:/20-人才申报/0-科研成果库/1-论文/2026-ChinaMM会议-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文.pdf',
        r'D:/20-人才申报/职称/2026职称申报/1-论文-职称申报材料/2026-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文.pdf'),
       (r'D:/20-人才申报/0-科研成果库/1-论文/2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf',
        r'D:/20-人才申报/职称/2026职称申报/1-论文-职称申报材料/2026-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention-ICTTS-论文.pdf')]
h=lambda p: hashlib.md5(open(p,'rb').read()).hexdigest()
for a,b in pairs:
    print('==',os.path.basename(a)[:50])
    for p in (a,b):
        d=pymupdf.open(p)
        print('  ',os.path.getsize(p)//1024,'KB md5',h(p)[:10],'页数',d.page_count)
        print('   首页前200:',d[0].get_text()[:200].replace(chr(10),' | ')[:200])

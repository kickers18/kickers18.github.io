import pymupdf, os
base=r'D:/20-人才申报/0-科研成果库/1-论文'
fs={'chinamm':'2026-ChinaMM会议-Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization-ChinaMM-论文.pdf',
    'ictts':'2026-ICTTS-会议-SIGNet Multi-agent Trajectory Reconstruction with Hierarchical Social-Interactive Graph Attention.pdf'}
for k,f in fs.items():
    d=pymupdf.open(os.path.join(base,f))
    for i in [0,1]:
        d[i].get_pixmap(dpi=110).save(f'{k}_p{i+1}.png')
    print(k,'页数',d.page_count)

import json,urllib.request,urllib.parse
def q(title):
    u="https://api.crossref.org/works?rows=3&select=DOI,title,container-title,published,author&query.bibliographic="+urllib.parse.quote(title)
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-check/1.0 (mailto:renwenqi@hikvision.com)'}),timeout=40)
    return json.loads(r.read().decode())['message']['items']
for t in ["Multimodal Tool Calling via Data Synthesis for Scalable Zero-Shot Generalization",
          "SIGNet Multi-agent Trajectory Reconstruction Hierarchical Social-Interactive Graph Attention"]:
    print("==",t[:60])
    try:
        items=q(t)
        if not items: print("   无结果")
        for it in items:
            print("   ",(it.get('title') or [''])[0][:80])
            print("      DOI:",it.get('DOI'),"| 刊/集:",(it.get('container-title') or [''])[0][:60],"| 年:",(it.get('published',{}).get('date-parts') or [['?']])[0])
            au=[(a.get('given','')+' '+a.get('family','')).strip() for a in it.get('author',[])][:4]
            print("      作者:",', '.join(au))
    except Exception as e:
        print("   ERR",e)

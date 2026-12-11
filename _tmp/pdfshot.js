const {chromium}=require('playwright');
(async()=>{
const b=await chromium.launch({executablePath:require('os').homedir()+'/.agent-browser/browsers/chrome-147.0.7727.56/chrome.exe'});
const p=await b.newPage({viewport:{width:900,height:1250}});
await p.goto('file:///D:/20-%E4%BA%BA%E6%89%8D%E7%94%B3%E6%8A%A5/0-%E7%A7%91%E7%A0%94%E6%88%90%E6%9E%9C%E5%BA%93/1-%E8%AE%BA%E6%96%87/2026-ICTTS-%E4%BC%9A%E8%AE%AE-SIGNet%20Multi-agent%20Trajectory%20Reconstruction%20with%20Hierarchical%20Social-Interactive%20Graph%20Attention-%E6%AD%A3%E5%BC%8F%E7%89%88.pdf',{waitUntil:'load',timeout:60000});
await p.waitForTimeout(4000);
await p.screenshot({path:'chrome_pdf.png'});
await b.close();
})();

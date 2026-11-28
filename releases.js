(async()=>{
 const repo='derogold/derogold-core',status=document.querySelector('#release-status'),list=document.querySelector('#packages');
 try{
  const r=await fetch('https://api.github.com/repos/'+repo+'/releases/latest',{signal:AbortSignal.timeout(8000)});
  if(!r.ok)throw Error();
  const data=await r.json(); if(!data.tag_name||data.draft||data.prerelease||!Array.isArray(data.assets))throw Error();
  const rows=document.createDocumentFragment();
  for(const asset of data.assets){
   const u=new URL(asset.browser_download_url);
   if(u.origin!=='https://github.com'||!u.pathname.startsWith('/'+repo+'/releases/download/')||asset.state!=='uploaded')continue;
   const li=document.createElement('li'),a=document.createElement('a');a.href=u.href;a.textContent=asset.name;li.append(a);
   if(Number.isFinite(asset.size))li.append(' · '+(asset.size/1e6).toFixed(1)+' MB');rows.append(li);
  }
  status.textContent='Latest stable release: '+data.tag_name+(rows.childNodes.length?'':' · See GitHub for source and release notes.');
  list.replaceChildren(rows);
 }catch{status.textContent='The package list could not be loaded. Use the GitHub release link below.';}
})();

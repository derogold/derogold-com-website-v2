(async()=>{try{
 const response=await fetch('https://raw.githubusercontent.com/derogold/derogold-com-website-v2/master/credits.json',{signal:AbortSignal.timeout(9000)});
 if(!response.ok)return;
 const ul=document.querySelector('#credit-list'),known=new Map([...ul.querySelectorAll('a')].map(a=>[a.dataset.id,a.textContent]));
 for(const [id,name] of Object.entries(await response.json()))if(/^\d+$/.test(id)&&typeof name==='string'&&/^[a-z\d-]+$/i.test(name))known.set(id,name);
 const nodes=[...known].sort((a,b)=>a[1].localeCompare(b[1],'en')).map(([id,name])=>{const li=document.createElement('li'),a=document.createElement('a');a.href='https://github.com/'+name;a.dataset.id=id;a.textContent=name;li.append(a);return li});
 ul.replaceChildren(...nodes);
}catch{/* The published names stay visible offline. */}})();

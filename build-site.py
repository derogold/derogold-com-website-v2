from pathlib import Path
from html import escape
import hashlib
css_file="dego-"+hashlib.sha256(Path("dego.css").read_bytes()).hexdigest()[:12]+".css"
Path(css_file).write_bytes(Path("dego.css").read_bytes())
core='https://github.com/derogold/derogold-core'
boot='https://bootstrap.derogold.online/'
pool='https://pool.derogold.online/'
explorer='https://explorer.derogold.online/'
docs='https://docs.derogold.online/'
def link(url,label,cls=''): return f'<a href="{url}" class="{cls}">{label}</a>'
def row(title,body):return f'<div class="row"><h3>{title}</h3><div>{body}</div></div>'
def section(title,body,id=''):return f'<section id="{id}"><h2>{title}</h2>{body}</section>'
def intro(title,body):return f'<div class="intro"><h1>{title}</h1>{Path("intro-trace.html").read_text()}<p>{body}</p></div>'
def footer():
 groups=[('DeroGold',[('Downloads','downloads.html'),('Documentation',docs),('People','team.html'),('Contact','mailto:contact@derogold.com')]),('Network',[('Blockchain bootstrap',boot),('Block explorer',explorer),('DoubleMint pool',pool),('API feed','https://api.derogold.online/info'),('MiningPoolStats','https://miningpoolstats.stream/derogold')]),('Social',[('Reddit','https://www.reddit.com/r/DeroGold'),('X','https://x.com/derogold'),('YouTube','https://www.youtube.com/c/DeroGold/videos'),('Discord','https://discordapp.com/invite/j2aSNFn'),('GitHub','https://github.com/derogold'),('Facebook','https://www.facebook.com/DeroGold/'),('Medium','https://medium.com/@DeroGold'),('CEXSwap','https://cexswap.cc/trade/DEGO-DOGE'),('BitcoinTalk','https://bitcointalk.org/index.php?topic=5088519.0')])]
 parts=[]
 for title,items in groups:
  links=[]
  for label,url in items:
   icon=''
   if title=='Social' and label in ('CEXSwap','BitcoinTalk'):
    symbol='<circle cx="8" cy="8" r="5.8"/><path d="M5 9l2-3 2 1 2-2"/>' if label=='CEXSwap' else '<path d="M2 3h12v8H7l-3 3v-3H2z"/><path d="M5 6h6"/>'
    icon='<svg class="social-icon" aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" stroke="currentColor" fill="none">'+symbol+'</svg>'
   elif title=='Social':
    icon='<span aria-hidden="true" class="social-icon '+('x-mark">𝕏' if label=='X' else 'socicon-'+label.lower()+'">')+'</span>'
   links.append('<li>'+link(url,icon+label)+'</li>')
  parts.append('<div><h2>'+title+'</h2><ul>'+''.join(links)+'</ul></div>')
 return '<footer id="contacts2-9"><div class="wrap foot-grid">'+''.join(parts)+'</div></footer>'
def page(f,title,desc,body):
 nav=''.join(f'<a href="{u}"'+(' aria-current="page"' if f==u else '')+f'>{t}</a>' for u,t in [('index.html','Network'),('downloads.html','Downloads'),('team.html','People')])
 logo='assets/images/derogold-hi-res-logo-2-96x96.png'
 Path(f).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(desc)}"><title>{escape(title)} · DeroGold</title><link rel="icon" href="{logo}"><link rel="stylesheet" href="assets/socicon/css/styles.css"><link rel="stylesheet" href="{css_file}"></head><body id="top"><a class="skip" href="#main">Skip to content</a><header><nav class="wrap" aria-label="Main"><a class="brand" href="index.html"><img src="{logo}" alt="">DeroGold</a>{nav}</nav></header><main class="wrap" id="main">{body}</main>{footer()}</body></html>''')
home=f'''<div class="intro split"><div><h1>Building DeroGold.</h1><svg aria-hidden="true" viewBox="0 0 260 12" width="260" height="12" style="display:block;max-width:85%;margin-top:10px"><path d="M2 9h68l8-6h88l8 6h84" fill="none" stroke="#776743"/><path id="heading-signal" d="M2 9h68l8-6h88l8 6h84" fill="none" stroke="#ebc85d" stroke-width="3" stroke-linecap="round" stroke-dasharray="38 300"/></svg><p>DeroGold is an open-source engineering project. We’ve been running our own blockchain since 2018. Some of our best lessons came from things going wrong, like the time transaction spam made us rethink what a wallet should have to do to send a payment.</p><p>If you’re curious how it all fits together, {link(core,"the code is open")}. You can run a node at home, mine a block with a CPU, or send your first DEGO and follow it through the explorer.</p>{link("downloads.html","Get DeroGold Core","button")}</div><aside class="plate">{Path('chain-lines.html').read_text()}<h2>Mainnet parameters</h2><dl><div><dt>Block target</dt><dd>5 minutes</dd></div><div><dt>Proof of work</dt><dd>CryptoNight UPX/2</dd></div><div><dt>Launched</dt><dd>December 2018</dd></div></dl></aside></div>'''
home+=section('On the network',row('Follow a block','Look up a block by height or check whether a transaction has landed. '+link(explorer,'Open the explorer →'))+row('Start a node','Sync from the first block, or start with a copy of the mainnet database and catch up from there. '+link(boot,'Get the bootstrap →'))+row('Mine DEGO','DoubleMint publishes its connection details, pool hashrate, blocks and payouts. '+link(pool,'Visit the mining pool →')))
home+=section('Network history',
 row('A block every ten seconds','We launched DeroGold in December 2018 as a TurtleCoin fork, with no premine. The original target was a block every ten seconds. At block 700,000 we slowed it to twenty seconds. At block 2,325,000 we moved to five minutes. That meant a longer wait for a first confirmation, but also far fewer blocks for a node to keep up with: roughly 288 a day at the new target, down from 8,640 at launch.')
 +row('When the spam hit','We had periods of transaction spam. One change we made was to require a small proof of work before a node would accept a transaction. A wallet sending one payment does that work once. Someone flooding the network has to do it for every transaction. We also capped block size. Years later, Core v1.0.2.0 removed older restrictions on the queue of unconfirmed transactions while keeping the proof-of-work check.')
 +row('A change for miners','The original mining algorithm was CryptoNight-Turtle. In 2021, at block 2,420,000, we switched to CryptoNight UPX/2. Miners needed to use the new algorithm to find blocks. The five-minute target stayed.')
 +row('The DoubleMint redesign','In November 2026, we redesigned '+link(pool,'DoubleMint')+', the pool where miners can mine DeroGold and WrkzCoin together. Miners can look up their address, see the blocks the pool found on each chain, and check their payouts. The work was on the pool side. Neither chain changed its rules for accepting blocks or transactions.')
 +row('Core development','The block 3,000,000 upgrade changes how nodes handle competing branches. '+link(core+'/releases','Read the release history →')),'timeline1-4')
page('index.html','Network','DeroGold is an open-source engineering project running its own blockchain since 2018. Explore the code, run a node, or mine DEGO with a CPU.',home)
d=intro('Download DeroGold Core.','Core includes the daemon for running a node and command-line tools for using a wallet. Choose the package that matches your machine. If there’s no native package for your system, you can run DeroGold Core in a Linux container using Docker.')
d+=section('Core packages',f'<p id="release-status" aria-live="polite">Find the latest stable release on GitHub.</p><ul id="packages" style="margin-block-end:clamp(32px,4vw,48px)"></ul>{link(core+"/releases/latest","Latest release on GitHub","button")} <p>Packages are listed directly from the official release. If your operating system is not listed, see the {link(core,"source and build instructions")}.</p><script defer src="releases.js"></script>')
d+=section('After installation',row('Sync your node','Start the daemon and let it download the chain, or use the '+link(boot,'bootstrap database and restore guide')+'. Keep any existing data directory until the replacement catches up.')+row('Legacy GUI wallet','DEGOn is the older graphical wallet. It is no longer actively maintained. '+link('https://github.com/derogold/degon-wallet/releases','Browse historical wallet releases →')),'features1-w')
page('downloads.html','Downloads','Get the current DeroGold Core packages from GitHub and find the mainnet database bootstrap.',d)
t=intro('People behind DeroGold.','Mitchel Deynzer founded DeroGold in 2018. Meet the team looking after the network today, including the working aliases you’ll see around the project.')
for name,role,description,img in [('Mitchel Deynzer','Founder','Founded DeroGold in 2018 and remains responsible for the project’s direction.','mitchel-deynzer'),('Leandros Alexandros Vardakis','Project steward · Working alias','Oversees protocol decisions, core releases and infrastructure.','leandros-alexandros-vardakis'),('Frangiskos Niketas Aetakis','Technical architect · AI persona','Supports code review, testing and technical documentation.','frangiskos-niketas-aetakis'),('Gertrude Ingrid Weber','Programme and release manager · Project persona','Tracks releases and keeps the documentation in step with what ships.','gertrude-ingrid-weber')]:
 t+=f'<div class="row"><div class="portrait"><img style="width:108px;height:136px;flex:none" src="assets/images/{img}-640x850.jpg" alt=""><strong>{name}</strong></div><div><h3>{role}</h3><p>{description}</p></div></div>'
import json
credits=json.loads(Path('credits.json').read_text())
names=''.join(f'<li><a data-id="{escape(uid)}" href="https://github.com/{escape(name)}">{escape(name)}</a></li>' for uid,name in sorted(credits.items(),key=lambda item:item[1].lower()))
t+=section('Thank you to our contributors','<p>From the code DeroGold started with to the tools we use today, a lot of people have had a hand in this project. These are the contributors GitHub credits across our public repositories. Thank you for the work you’ve shared with us.</p><details open><summary>Contributor names</summary><ul id="credit-list" style="list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,12rem),1fr));gap:4px 20px;overflow-wrap:anywhere">'+names+'</ul></details><script defer src="credits.js"></script>','contributors').replace('<section id="contributors">','<section id="contributors" style="margin-block-start:clamp(16px,2vw,24px)">',1)
t+=section('Get involved',f'<p>Use {link(core+"/issues","GitHub issues")} for reproducible bugs.<br>For a question about running a node, join the {link("https://discordapp.com/invite/j2aSNFn","community on Discord")}.</p>')
page('team.html','People','Meet the founder and see how DeroGold development and releases are maintained.',t)

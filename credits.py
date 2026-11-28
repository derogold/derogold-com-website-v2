"""Keep every GitHub contributor ID previously credited, even after repo archival."""
import json, subprocess, re
from pathlib import Path
def rows(endpoint,query):
 return [json.loads(x) for x in subprocess.check_output(['gh','api','--paginate',endpoint,'--jq',query],text=True).splitlines() if x]
p=Path('credits.json')
people=json.loads(p.read_text()) if p.exists() else {}
repos=rows('orgs/derogold/repos?type=public&per_page=100','.[]|{full_name,size}')
for repo in repos:
 if not repo['size']:continue
 for user in rows('repos/'+repo['full_name']+'/contributors?per_page=100','.[]|select(.type=="User")|{id,login}'):
  if not re.fullmatch('[A-Za-z0-9-]+',user['login']):raise ValueError('unexpected account name')
  people[str(user['id'])]=user['login']
assert repos and people
p.write_text(json.dumps(people,sort_keys=True,indent=2)+'\n')
print(len(repos),'repos;',len(people),'credited accounts')

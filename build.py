from pathlib import Path
import html,re,subprocess

def render(md):
    return subprocess.run(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=md,text=True,capture_output=True,check=True).stdout

def split(md):
    parts=re.split(r'^## (.+)$',md,flags=re.M)
    return parts[0],[(parts[i],parts[i+1].strip()) for i in range(1,len(parts),2)]

def esc(s): return html.escape(s,quote=True)

def clean(s):
    return re.sub(r'^- \[ \] .*(?:\n|$)|^\*\*Do you agree(?: to Rule 1)?\?\*\*\s*|^Choose:\s*','',s,flags=re.M)

intro,rules=split(Path('Scientific_Debate_Rules.md').read_text())
r=dict(rules)
def field(id,title,md,extra):
    top,detail=md.split('### Expanded explanation (Disagreed)',1)
    return f'''<section class="rule" id="{id}"><h3>{esc(title)}</h3>{render(clean(top))}
    <fieldset><legend>Do you agree?</legend><div class="choices"><label><input type="radio" name="{id}" value="yes"> Agreed</label><label><input type="radio" name="{id}" value="no"> Disagreed</label></div></fieldset>
    <details class="explanation" id="{id}-explain"><summary>Expanded explanation</summary>{render(detail.strip())}</details>{extra}</section>'''
ruleblocks=[]
for id,title in [('consistency','Rule 1 — Definitional consistency'),('nothingness','Agreement 1 — Nothingness'),('measurement','Agreement 2 — Measurement')]:
    ruleblocks.append(field(id,title,r[title],''))
creation=r['Agreement 3 — Creation and destruction']
start,rest=creation.split('### Option A — Local creation and destruction',1)
a,rest=rest.split('### Expanded result (Local selected)',1)
ares,rest=rest.split('### Option B — Fundamental creation and destruction',1)
b,bres=rest.split('### Expanded result (Fundamental selected)',1)
ruleblocks.append(f'''<section class="rule" id="creation"><h3>Agreement 3 — Creation and destruction</h3>{render(start)}
<fieldset><legend>Which meaning applies to the claim?</legend><div class="option"><label><input type="radio" name="creation" value="local"> Local creation and destruction</label>{render(clean(a))}</div><div class="option"><label><input type="radio" name="creation" value="fundamental"> Fundamental creation and destruction</label>{render(clean(b))}</div></fieldset>
<details id="local-result" class="explanation"><summary>Expanded result — local</summary>{render(ares)}</details>
<details id="fundamental-result" class="explanation"><summary>Expanded result — fundamental</summary>{render(bres)}</details></section>''')
ruleblocks.append(f'<section class="rule" id="classification"><h3>Rule 2 — Correct classification</h3>{render(r["Rule 2 — Correct classification"])}</section>')
ruleblocks.append(f'<details class="rule" id="outcomes"><summary>Debate outcomes and governing principle</summary><div class="table-wrap">{render(r["Debate outcomes"])}</div></details>')
groups=[]
for key,name,file,pattern in [('science','Scientific examples','Scientific_Debate_Examples.md',r'Example \d+ — '),('religion','Religious debates','Religious_Debate_Examples.md',r'\d+\. ')]:
    intro,sections=split(Path(file).read_text())
    intro=re.sub(r'^# .+\n','',intro,count=1)
    examples=[];remaining=[]
    for title,body in sections:
        if re.match(pattern,title):
            n=len(examples)+1
            content=render(body)
            examples.append(f'<details class="case" data-category="{key}" id="{key}-{n}"><summary><span class="case-number">{n:02d}</span><span>{esc(re.sub(pattern,"",title,count=1))}</span></summary><article>{content}</article></details>')
        else: remaining.append(f'<h3>{esc(title)}</h3>{render(body)}')
    groups.append(f'<section class="example-group" id="{key}"><h3>{name} <span class="count">{len(examples)}</span></h3><div class="group-intro">{render(intro)}</div>{"".join(examples)}<details class="summary-notes"><summary>Summary and educational notes</summary><div class="table-wrap">{"".join(remaining)}</div></details></section>')

layout=Path('template.html').read_text()
output=layout.replace('<!--RULES-->', '\n'.join(ruleblocks)).replace('<!--EXAMPLES-->', '\n'.join(groups))
Path('index.html').write_text(output)
assert output.count('class="case"')==17
assert output.count('Correct classification:')==17

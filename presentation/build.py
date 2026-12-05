"""Build/check the Rutgers deck with one figure generator and the Artifact Tool.

No experiments run. --check leaves the final PowerPoint unchanged. --capture
explicitly promotes manual edits in the final PowerPoint into layout/text/notes
sources. Default builds and validates before replacing the closed final deck.
"""
from pathlib import Path
import argparse,hashlib,json,os,shutil,subprocess,sys,zipfile
import xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent

def capture():
    final=HERE/'output/08_Wei_Q01.pptx';data=final.read_bytes();(HERE/'assets').mkdir(exist_ok=True)
    texts=[];tables=[];notes=[]
    ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
    with zipfile.ZipFile(final) as z:
        count=len([n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')])
        if count!=10:raise ValueError('Expected the agreed 10-slide layout; review any slide-count change first')
        for i in range(1,count+1):
            r=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
            for sp in r.findall('.//p:sp',ns):
                info=sp.find('p:nvSpPr/p:cNvPr',ns);body=sp.find('p:txBody',ns)
                if info is None or body is None:continue
                text='\n'.join(''.join(t.text or '' for t in p.findall('.//a:t',ns)) for p in body.findall('a:p',ns))
                if text.strip():texts.append(dict(slide=i,name=info.get('name'),source_text=text,text=text))
            for j,t in enumerate(r.findall('.//a:tbl',ns)):
                tables.append(dict(slide=i,index=j,source_values=[[''.join(x.text or '' for x in c.findall('.//a:t',ns)) for c in row.findall('a:tc',ns)] for row in t.findall('a:tr',ns)]))
            rel=ET.fromstring(z.read(f'ppt/slides/_rels/slide{i}.xml.rels'));tgt=[x.get('Target') for x in rel if x.get('Type','').endswith('/notesSlide')][0]
            nr=ET.fromstring(z.read('ppt/notesSlides/'+tgt.split('/')[-1]));body=[]
            for sp in nr.findall('.//p:sp',ns):
                ph=sp.find('p:nvSpPr/p:nvPr/p:ph',ns)
                if ph is not None and ph.get('type')=='body':body=[''.join(x.text or '' for x in p.findall('.//a:t',ns)) for p in sp.findall('p:txBody/a:p',ns)]
            # Normalize native Notes/Sources formatting back into editable scripts.
            if body and body[0]=='Notes':
                body=body[1:]
                if 'Sources' in body:
                    split=body.index('Sources')
                    spoken='\n\n'.join(t for t in body[:split] if t.strip())
                    sources='\n'.join(body[split+1:]).strip()
                    notes.append(spoken+('\nSources:\n'+sources if sources else ''))
                else:notes.append('\n\n'.join(t for t in body if t.strip()))
            else:notes.append('\n'.join(body))
    (HERE/'assets/layout.pptx').write_bytes(data)
    (HERE/'content.json').write_text(json.dumps(dict(slides=count,template='assets/layout.pptx',template_sha256=hashlib.sha256(data).hexdigest(),texts=texts,tables=tables),indent=2,ensure_ascii=False)+'\n')
    (HERE/'speaker_notes.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False)+'\n')
    print('Captured final deck into editable layout, text and notes sources. No deck rebuild performed.')

def main():
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group();g.add_argument('--check',action='store_true');g.add_argument('--capture',action='store_true');args=p.parse_args()
    if args.capture:capture();return
    cache=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies'
    node=Path(os.environ.get('REIG_NODE',cache/'node/bin/node'))
    modules=Path(os.environ.get('REIG_NODE_MODULES',cache/'node/node_modules'))
    python=Path(os.environ.get('REIG_RUNTIME_PYTHON',cache/'python/bin/python3'))
    if not node.is_file() or not (modules/'@oai/artifact-tool').is_dir():
        p.error('Slide builds require the Codex bundled Artifact Tool. Set REIG_NODE and REIG_NODE_MODULES; figures.py and research experiments use ordinary Python independently.')
    skill=os.environ.get('REIG_PRESENTATIONS_SKILL_DIR')
    if not skill:
        candidates=sorted((Path.home()/'.codex/plugins/cache/openai-primary-runtime/presentations').glob('*/skills/presentations'))
        if not candidates:p.error('Set REIG_PRESENTATIONS_SKILL_DIR to the installed presentation skill')
        skill=str(candidates[-1])
    subprocess.run([sys.executable,str(HERE/'figures.py')],cwd=HERE.parent,check=True)
    stage=HERE/'.build/active';stage.mkdir(parents=True,exist_ok=True)
    link=stage/'node_modules'
    if link.is_symlink() and link.resolve()!=modules.resolve():link.unlink()
    if not link.exists():link.symlink_to(modules,target_is_directory=True)
    script=stage/'build.mjs';shutil.copy2(HERE/'build.mjs',script)
    env=dict(os.environ,REIG_PRESENTATION_DIR=str(HERE),REIG_CHECK_ONLY='1' if args.check else '0',REIG_RUNTIME_PYTHON=str(python),REIG_PRESENTATIONS_SKILL_DIR=skill,RUNTIME_NODE_MODULES=str(modules))
    subprocess.run([str(node),'--check',str(script)],cwd=HERE.parent,env=env,check=True)
    subprocess.run([str(node),str(script)],cwd=HERE.parent,env=env,check=True)
if __name__=='__main__':main()

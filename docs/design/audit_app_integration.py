"""Reproduce the V2 integration assessment against an existing app and the design generators.

Requires Python 3.10+, Node.js (for legacy core execution) and Inkscape (for
stroke-inclusive SVG bounds). Does not modify index.html or generated studies.

Example:
    python docs/design/audit_app_integration.py
    python docs/design/audit_app_integration.py --index /path/to/v1.1/index.html
"""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from json import loads, dumps
from generate_math_notation import numeric
from generate_expression_scope import parse, render
from generate_semantic import FULL, glyph as semantic_glyph, STROKE
from generate_relations import BELONG, TRANSFER, replace, glyph as relation_glyph

ROOT=Path(__file__).resolve().parents[2]
U=25
NODE=r"""
const fs=require('node:fs'), vm=require('node:vm');
const html=fs.readFileSync(process.argv[1],'utf8');
const source=html.match(/<script>([\s\S]*?)<\/script>/)[1];
new vm.Script(source);
const core=source.split('  const previewPane')[0];
const cfg={text:'',x:180,scale:1,wrap:false,colGap:90,strokeWidth:2,color:'#00ff00',glowOn:false,glow:0,connectors:true,exportBg:'black'};
const inputs=['20','2 + 3 × 4 = 14','Construct 20','Construct',
 'Immediately activate a dormant construct under asserted authorization.',
 'A system transfers energy to a system.'];
const results=[];
if(core.includes('function buildLayout(')){
 const api=vm.runInNewContext(core+'\n;({buildLayout})');
 for(const input of inputs){
  const result=api.buildLayout({...cfg,text:input},500);
  results.push({input,primitives:result.geometry.items.length,bounds:result.geometry.bounds,unsupported:result.unsupported});
 }
} else {
 const api=vm.runInNewContext(core+'\n;({SvgRecorder,SvgAlienRenderer,layoutAndRender})');
 for(const input of inputs){
  const rec=new api.SvgRecorder({strokeWidth:2,stroke:'#00ff00'});
  const res=api.layoutAndRender({renderer:new api.SvgAlienRenderer(rec),cfg:{...cfg,text:input},heightPx:500});
  results.push({input,primitives:rec.items.length,endY:res.endY});
 }
}
console.log(JSON.stringify({title:html.match(/<title>(.*?)<\/title>/)?.[1],results}));
"""

def app_audit(path):
    r=run(['node','-e',NODE,str(path.resolve())],capture_output=True,text=True,check=True)
    audit=loads(r.stdout)
    samples={item['input']:item for item in audit['results']}
    assert samples['20']['primitives']==0
    assert samples['2 + 3 × 4 = 14']['primitives']==0
    assert samples['Construct 20']['primitives']==samples['Construct']['primitives']
    return audit

def measure():
    samples={
        '20 Circuit':numeric('A',20),
        '20 Orbital':numeric('B',20),
        '65535 Circuit':numeric('A',65535),
        '65535 Orbital':numeric('B',65535),
        'Maximum uint64 Circuit':numeric('A',2**64-1),
        'Maximum uint64 Orbital':numeric('B',2**64-1),
        '2+3*4=14 Orbital':render('B',parse('2+3*4=14'))[0],
        '2*(3+4*(5+1))=54 Orbital':render('B',parse('2*(3+4*(5+1))=54'))[0],
        'Full command semantic':semantic_glyph(FULL).svg(STROKE),
        'Belongs assertion':relation_glyph(BELONG).svg(STROKE),
        'Transfer assertion':relation_glyph(TRANSFER).svg(STROKE),
        'Immediate transfer command':relation_glyph(replace(TRANSFER,mood='command',immediate=True)).svg(STROKE),
    }
    measured={}
    with TemporaryDirectory() as tmp:
        f=Path(tmp)/'measure.svg'
        for name,data in samples.items():
            f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="500" height="1000" viewBox="0 0 500 1000"><g id="art" color="#000" transform="translate(100 100) scale({U})">{data}</g></svg>')
            p=run(['inkscape',str(f),'--query-all'],capture_output=True,text=True,check=True)
            row=next(s.split(',') for s in p.stdout.splitlines() if s.startswith('art,'))
            measured[name]={'width_px':round(float(row[3]),3),'height_px':round(float(row[4]),3)}
    return measured

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--index',type=Path,default=ROOT/'index.html')
    args=parser.parse_args()
    print(dumps({'legacy':app_audit(args.index),'reference_U_px':U,'geometry':measure()},indent=2,ensure_ascii=False))

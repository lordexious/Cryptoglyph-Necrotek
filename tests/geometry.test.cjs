// Run with node --test tests/geometry.test.cjs (no external dependencies).
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const original=html.match(/<script>([\s\S]*?)<\/script>/)[1];
// Compile the complete app and test the pure layout and export functions separately.
new vm.Script(original);
const core=original.slice(0,original.indexOf('  const previewPane'));
const api=vm.runInNewContext(core+'\n;({GeometryRenderer,buildLayout,exportFrame,makeSVG,paintGeometry})');
const cfg={text:'',x:180,scale:1,wrap:true,colGap:90,strokeWidth:2,color:'#00ff00',glowOn:false,glow:0,connectors:true,exportBg:'black'};
const layout=(text,opts={},height=520)=>api.buildLayout({...cfg,text,...opts},height);
test('all 26 Latin glyphs and legacy punctuation render; case-insensitive',()=>{
  for(const c of 'abcdefghijklmnopqrstuvwxyz.,'){
    const a=layout(c),b=layout(c.toUpperCase());
    assert(a.geometry.items.length>0,c);
    assert.equal(JSON.stringify(a.geometry.items),JSON.stringify(b.geometry.items));
    assert.equal(a.unsupported.length,0);
  }
});
test('unsupported characters are reported and preserve separation',()=>{
  const a=layout('A1☃?B');
  assert.equal(a.unsupported.join(''),'1☃?');
  const a2=layout('AB');
  assert(a.geometry.bounds.maxY>a2.geometry.bounds.maxY);
});
test('spaces, tabs and newlines preserve distinct structure',()=>{
  assert(layout('A   B').geometry.bounds.maxY>layout('A B').geometry.bounds.maxY);
  assert(layout('A\tB').geometry.bounds.maxY>layout('A B').geometry.bounds.maxY);
  assert.equal(layout('A\r\nB').columns,2);
  assert.equal(layout('A\n\nB').columns,3);
});
test('automatic word wrapping and minimum safe column spacing',()=>{
  assert(layout('many words for wrapping test',{colGap:30},90).columns>1);
  assert.equal(layout('many words for wrapping test',{wrap:false},90).columns,1);
  const g=layout('a\na',{colGap:30}).geometry;
  const ellipses=g.items.filter(x=>x.t==='ellipse');
  assert(ellipses[1].cx-ellipses[0].cx>=65);
});
test('ambiguity connector uses bottom-half arc in both geometry and SVG',()=>{
  for(const a of 'dfgst') for(const b of 'dfgst'){
    const {geometry}=layout(a+b);
    assert.equal(geometry.items.filter(i=>i.t==='arcBottom').length,1);
    assert.equal(layout(a+b,{connectors:false}).geometry.items.filter(i=>i.t==='arcBottom').length,0);
    const svg=api.makeSVG(geometry,cfg,api.exportFrame(geometry,cfg));
    assert.match(svg,/ A 8 7 0 0 1 /);
  }
});
test('full composition bounds include every glyph even when preview is tiny',()=>{
  const composition=layout('Persistent ancient machine language '.repeat(25),{wrap:false},100);
  const config={...cfg,scale:1.75};
  const f=api.exportFrame(composition.geometry,config);
  const b=composition.geometry.bounds;
  assert(f.height>100);
  assert(b.minX*config.scale+f.tx>=0);
  assert(b.maxX*config.scale+f.tx<=f.width);
  assert(b.minY*config.scale+f.ty>=0);
  assert(b.maxY*config.scale+f.ty<=f.height);
  const svg=api.makeSVG(composition.geometry,config,f);
  assert.match(svg,/scale\(1\.75\)/);
  assert.match(svg,/stroke-width="2"/);
  assert(!svg.includes('filter='));
});
test('transparent and black backgrounds export as selected',()=>{
  const g=layout('abc').geometry,f=api.exportFrame(g,cfg);
  assert(api.makeSVG(g,cfg,f).includes('<rect'));
  assert(!api.makeSVG(g,{...cfg,exportBg:'transparent'},f).includes('<rect'));
});
test('canvas draws precisely one path per recorded primitive',()=>{
  const g=layout('dfga').geometry;
  const calls=[];
  const ctx={beginPath(){calls.push('begin')},stroke(){calls.push('stroke')},ellipse(...v){calls.push(v)},moveTo(){},lineTo(){}};
  api.paintGeometry(ctx,g,cfg);
  assert.equal(calls.filter(v=>v==='stroke').length,g.items.length);
  assert(calls.some(v=>Array.isArray(v)&&v[5]===0&&v[6]===Math.PI&&v[7]===false));
});

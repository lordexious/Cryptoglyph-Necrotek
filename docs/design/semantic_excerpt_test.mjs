/*
 * Reference fixture for passage-level semantic translation, not a free-text parser or glyph decoder.
 * Node 18+; reads only the typed semantic data, not the original English paragraph.
 */
import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import assert from 'node:assert/strict';

const doc=JSON.parse(readFileSync(new URL('./excerpt-semantics.json',import.meta.url),'utf8'));
const entities=new Map(doc.entities.map(e=>[e.id,e]));
const clauses=new Map(doc.clauses.map(e=>[e.id,e]));
const entity=id=>{assert(entities.has(id),'Unknown entity '+id);return entities.get(id);};
const clause=id=>{assert(clauses.has(id),'Unknown clause '+id);return clauses.get(id);};
const count=n=>{assert.match(n,/^(0|[1-9]\d*)$/);return BigInt(n);};

function regimen(id) {
    const g=entity(id);assert.equal(g.category,'treatment_group');
    if(g.regimen.kind==='receive'){
        const r=g.regimen;assert.equal(r.duration.unit,'day');
        return `${count(r.duration.value)} days of ${entity(r.treatment).label}`;
    }
    assert.equal(g.regimen.kind,'no_treatment_in_class');
    return 'no '+g.regimen.class;
}
function groupLabel(id) {
    const r=entity(id).regimen;
    return r.kind==='receive' ? `${count(r.duration.value)}-day ${entity(r.treatment).label}` : regimen(id);
}
function date(s) {
    assert.match(s,/^\d{4}-\d{2}-\d{2}$/);
    const d=new Date(s+'T00:00:00Z'); assert.equal(d.toISOString().slice(0,10),s);
    return new Intl.DateTimeFormat('en-US',{timeZone:'UTC',month:'long',day:'numeric',year:'numeric'}).format(d);
}
// These are deterministic surface realizations of the reference predicate frames,
// not an unrestricted natural-language generator. All data-bearing values come
// from the semantic fixture; no stored source paragraph is used.
function realize(d) {
    const [a,b,c,stop,f]=d.clauses;
    assert.equal(a.predicate,'random_assignment');assert.equal(a.period.relation,'between');
    const as=a.assignments.map(x=>`${regimen(x.group)} (${count(x.assigned)})`).join('; ');
    const p1=`From ${date(a.period.start)} to ${date(a.period.end)}, ${count(a.population.count)} participants at ${count(a.setting.sites)} sites in ${count(a.setting.countries)} countries were randomized among ${a.assignments.length} regimens: ${as}.`;
    assert.equal(b.predicate,'adaptive_analysis'); assert(b.qualifiers.includes('scheduled'));
    assert.equal(c.predicate,'criterion_met');assert.equal(c.at_event,b.id);
    assert.equal(c.quantifier,'each');assert.equal(c.criterion.kind,'inferiority_threshold');
    assert.equal(c.criterion.predefined,true);assert.equal(c.criterion.comparison,'strictly_less_than');
    assert.equal(c.criterion.quantity.unit,'percent');assert.equal(c.criterion.quantity.measure,'probability');
    assert.equal(c.criterion.proposition.predicate,'optimal_treatment');assert.equal(c.criterion.proposition.candidate,'each_subject');
    assert.equal(stop.predicate,'cease');assert.equal(stop.trigger,c.id);
    const arms=c.subjects.map(groupLabel).join(' and ');
    const p2=`At the scheduled adaptive analysis, the ${arms} groups each met the predefined inferiority threshold: less than ${c.criterion.quantity.value}% probability of being the optimal treatment in the ${entity(c.criterion.proposition.domain).label}. This triggered the cessation of ${stop.activity}.`;
    assert.equal(f.predicate,'death_outcome');assert.equal(f.time.relation,'by');assert.equal(f.time.unit,'day');
    const outcomes=f.outcomes.map(o=>`${count(o.deaths)} of ${count(o.denominator)} (${o.reported_percent}%) in the ${groupLabel(o.group)} group`).join('; ');
    return [p1,p2,`By day ${count(f.time.value)}, deaths were reported as follows: ${outcomes}.`].join('\n\n');
}

test('identity references are unique, scoped, and resolve',()=>{
    assert.equal(entities.size,doc.entities.length);
    assert.equal(clauses.size,doc.clauses.length);
    for(const e of doc.entities) if(e.regimen?.kind==='receive')entity(e.regimen.treatment);
    for(const a of clause('E1').assignments)entity(a.group);
    for(const a of clause('E3').subjects)entity(a);
    entity(clause('E3').criterion.proposition.domain);
    for(const a of clause('E5').outcomes)entity(a.group);
    clause(clause('E3').at_event);
    clause(clause('E4').trigger);
});
test('study period, population, setting and assignment match supplied passage',()=>{
    const a=clause('E1');
    assert.deepEqual(a.period,{relation:'between',start:'2020-03-01',end:'2026-03-13'});
    assert.equal(a.population.count,'442');
    assert.equal(a.setting.sites,'139');assert.equal(a.setting.countries,'18');
    assert.deepEqual(a.assignments,[{group:'G1',assigned:'162'},{group:'G2',assigned:'156'},{group:'G3',assigned:'124'}]);
    assert.equal(a.assignments.reduce((n,x)=>n+count(x.assigned),0n),count(a.population.count));
    assert.equal(regimen('G1'),'5 days of oseltamivir');
    assert.equal(regimen('G2'),'10 days of oseltamivir');
    assert.equal(regimen('G3'),'no antiviral');
});
test('threshold scope, comparison and probability meaning preserved',()=>{
    const a=clause('E3');
    assert.deepEqual(a.subjects,['G1','G2']);assert.equal(a.quantifier,'each');
    assert.equal(a.criterion.kind,'inferiority_threshold');assert(a.criterion.predefined);
    assert.equal(a.criterion.comparison,'strictly_less_than');
    assert.deepEqual(a.criterion.quantity,{value:'0.2',unit:'percent',measure:'probability'});
    assert.deepEqual(a.criterion.proposition,{predicate:'optimal_treatment',candidate:'each_subject',domain:'D2'});
    assert.equal(clause('E2').qualifiers[0],'scheduled');
    assert.equal(clause('E4').activity,'recruitment');assert.equal(clause('E4').trigger,'E3');
});
test('mortality counts, denominators and reported percentages are not conflated with assignments',()=>{
    const a=clause('E5');
    assert.equal(a.time.relation,'by');assert.equal(a.time.value,'90');
    assert.deepEqual(a.outcomes,[
      {group:'G3',deaths:'17',denominator:'124',reported_percent:'14'},
      {group:'G1',deaths:'32',denominator:'162',reported_percent:'20'},
      {group:'G2',deaths:'30',denominator:'155',reported_percent:'19'}
    ]);
    assert.notEqual(a.outcomes[2].denominator,clause('E1').assignments[1].assigned);
});
test('reference English realization derives from typed fields',()=>{
    const text=realize(doc);
    assert.match(text,/March 1, 2020 to March 13, 2026/);
    assert.match(text,/less than 0\.2% probability of being the optimal treatment/);
    assert.match(text,/30 of 155 \(19%\)/);
    assert.match(text,/cessation of recruitment/);
    console.log('\nReference semantic back-translation:\n'+text+'\n');
});

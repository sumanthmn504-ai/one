<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" 
content="width=device-width,initial-scale=1">
<title>Teacher Equity-Check Form</title>
<style>
body{font:16px system-ui,sans-serif;margin:0;padding:16px;background:#f5f6f8;color:#1b1f27;max-
width:640px;margin:auto}
h1{font-size:22px;margin:8px 0}h2{font-size:18px}
.banner{background:#fff3c4;border:2px solid #b7791f;border-radius:8px;padding:10px;font-weight:700}
form,section{background:#fff;border-radius:10px;padding:14px;margin:14px 0}
label{display:block;font-weight:600;margin-top:12px}small{color:#555}
select,input,button{width:100%;box-sizing:border-box;font:inherit;padding:11px;margin-
top:4px;border:1px solid #99a;border-radius:8px}
button{background:#3b3fb6;color:#fff;border:0;margin-top:16px;font-weight:700}
#msg{margin-top:10px;font-weight:600}.err{color:#b00020}.ok{color:#146c2e}
.rec{border:1px solid #ccd;border-radius:8px;padding:10px;margin-top:8px}
.rec button{width:auto;padding:6px 12px;margin-top:6px;background:#666}
</style></head><body>
<h1>Teacher Equity-Check Form</h1>
<div class="banner">SIMULATED DATA ONLY. Do not enter real student names, health details or 
individual fitness results.</div>
<form id="f" novalidate>
<label for="measure">Measure</label><select id="measure"></select><small id="help"></small>
<label for="grade">Grade</label><select id="grade"></select>
<label for="gender">Gender group</label><select id="gender"></select>
<label for="total">Students in this group (count)</label><input id="total" type="number" 
inputmode="numeric" min="5" max="500">
<label for="met">Students for whom the measure was met (count)</label><input id="met" type="number" 
inputmode="numeric" min="0" max="500">
<button type="submit">Save aggregate record</button><div id="msg" role="status" aria-
live="polite"></div>
</form>
<section><h2>Review records</h2>
<label for="filter">Show measure</label><select id="filter"></select>
<div id="list"></div></section>
<script>
// Edit only this block to update categories and measures
const CONFIG={
 measures:[
 {name:"Participation in PE activity",help:"Took part in the planned activity."},
 {name:"Access to equipment",help:"Had equipment for the activity when needed."},
 {name:"Activity choice offered",help:"Was offered at least two activity options."},
 {name:"Leadership opportunity",help:"Had a turn as captain, referee or organiser."}],
 grades:["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10"],
 genders:["Girls","Boys","Another / prefer not to say"],
 minGroup:5, maxGroup:500, gapPoints:10
};
const $=id=>document.getElementById(id);
function fill(el,items,first){el.innerHTML="";[first,...items].forEach((t,i)=>el.add(new 
Option(t,i?t:"")))}
fill($("measure"),CONFIG.measures.map(m=>m.name),"Choose a measure");
fill($("grade"),CONFIG.grades,"Choose a grade");
fill($("gender"),CONFIG.genders,"Choose a group");
fill($("filter"),CONFIG.measures.map(m=>m.name),"All measures");
$("measure").onchange=e=>$("help").textContent=(CONFIG.measures.find(m=>m.name===e.target.value)||{}
).help||"";
let records=[];
const pct=r=>Math.round(100*r.met/r.total);
function say(t,ok){$("msg").textContent=t;$("msg").className=ok?"ok":"err"}
function validate(r){
 if(!r.measure||!r.grade||!r.gender)return "Choose a measure, grade and gender group.";
 if(!Number.isInteger(r.total)||!Number.isInteger(r.met))return "Enter both counts as whole 
numbers.";
 if(r.total<CONFIG.minGroup)return "Group must have at least "+CONFIG.minGroup+" students, to 
protect privacy.";
 if(r.total>CONFIG.maxGroup)return "Group cannot exceed "+CONFIG.maxGroup+".";
 if(r.met<0||r.met>r.total)return "Met count must be between 0 and the group total.";
 return "";
}
$("f").onsubmit=e=>{
 e.preventDefault();
 const num=id=>$(id).value.trim()===""?NaN:Number($(id).value);
 const r={measure:$("measure").value,grade:$("grade").value,gender:$("gender").value,total:num("tota
l"),met:num("met")};
 const err=validate(r); if(err)return say(err,false);
 const i=records.findIndex(x=>x.measure===r.measure&&x.grade===r.grade&&x.gender===r.gender);
 if(i>=0)records[i]=r;else records.push(r);
 say(i>=0?"Record updated (simulated).":"Record saved (simulated).",true);
 $("total").value=$("met").value="";render();
};
function render(){
 const f=$("filter").value,shown=records.filter(r=>!f||r.measure===f);
 $("list").innerHTML=shown.length?"":"<p>No records yet.</p>";
 shown.forEach(r=>{
 const peers=records.filter(x=>x.measure===r.measure&&x.grade===r.grade);
 const gap=Math.max(...peers.map(pct))-pct(r); Page 6
 const d=document.createElement("div");d.className="rec";
 d.innerHTML=`<b>${r.measure}</b><br>${r.grade} · ${r.gender}<br>${r.met} of ${r.total} 
(${pct(r)}%) <small>simulated</small>`+
 (gap>=CONFIG.gapPoints?`<br><b class="err">Gap of ${gap} points: check access and choices for 
this group.</b>`:"")+"<br>";
 const b=document.createElement("button");b.textContent="Delete";
 b.onclick=()=>{records.splice(records.indexOf(r),1);render()};
 d.appendChild(b);$("list").appendChild(d);
 });
}
$("filter").onchange=render;render();
</script></body></html>

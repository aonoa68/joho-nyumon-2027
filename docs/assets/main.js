"use strict";
const $=id=>document.getElementById(id);
const menu=$("menu"), side=$("sidebar");
menu?.addEventListener("click",()=>{const open=side.classList.toggle("open");menu.setAttribute("aria-expanded",String(open))});
$("search")?.addEventListener("input",e=>{const query=e.target.value.trim().toLowerCase();document.querySelectorAll(".nav-week").forEach(a=>a.classList.toggle("hidden",!a.textContent.toLowerCase().includes(query)))});
let done=[];
try{const value=JSON.parse(localStorage.getItem("joho2027-progress")||"[]"); if(Array.isArray(value))done=[...new Set(value.filter(x=>Number.isInteger(x)&&x>=1&&x<=14))]}catch{}
function refresh(){document.querySelectorAll("[data-week]").forEach(e=>e.checked=done.includes(Number(e.dataset.week)));document.querySelectorAll("[data-indicator]").forEach(e=>e.textContent=done.includes(Number(e.dataset.indicator))?"復習済み":"");if($("progress-text"))$("progress-text").textContent=done.length+" / 14";if($("progress-bar"))$("progress-bar").style.width=(done.length/14*100)+"%"}
document.querySelectorAll("[data-week]").forEach(e=>e.addEventListener("change",()=>{const i=Number(e.dataset.week);done=e.checked?[...new Set([...done,i])]:done.filter(x=>x!==i);try{localStorage.setItem("joho2027-progress",JSON.stringify(done))}catch{}refresh()}));refresh();
function renderAxis(min){const chart=$("bar-chart");if(!chart)return;chart.replaceChildren();for(const [label,v] of [["日本",50183],["米国",86977]]){const col=document.createElement("div");col.className="column";const number=document.createElement("b");number.textContent=v.toLocaleString("ja-JP");const bar=document.createElement("div");bar.className="bar";bar.style.height=(v-min)/(100000-min)*82+"%";const name=document.createElement("span");name.textContent=label;col.append(number,bar,name);chart.append(col)}$("axis0").setAttribute("aria-pressed",min===0);$("axis75").setAttribute("aria-pressed",min===45000);$("axis-note").textContent="縦軸の下限："+min+"、上限：100,000ドル。日本50,183、米国86,977。数字は同じですが、見た目の差は変わります。";chart.setAttribute("aria-label",$("axis-note").textContent)}
$("axis0")?.addEventListener("click",()=>renderAxis(0));$("axis75")?.addEventListener("click",()=>renderAxis(45000));renderAxis(0);
function simulate(){if(!$("a-share"))return;const a=Number($("a-share").value),b=Number($("b-share").value);$("a-pct").textContent=a+"%";$("b-pct").textContent=b+"%";const x=100*((a/100)*(89/108)+(1-a/100)*(24/341)),y=100*((b/100)*(512/825)+(1-b/100)*(22/373));const root=$("sim-bars");root.replaceChildren();for(const [name,val] of [["女性",x],["男性",y]]){const row=document.createElement("div");row.className="sim-line";const n=document.createElement("b");n.textContent=name;const track=document.createElement("div");track.className="track";const fill=document.createElement("div");fill.className="fill";fill.style.width=val+"%";track.append(fill);const label=document.createElement("span");label.textContent=val.toFixed(1)+"%";row.append(n,track,label);root.append(row)}$("sim-result").textContent=y>x?"両部門で女性の合格率が高いのに、A・Fの合計では男性が高くなりました。":x>y?"A・Fの合計でも女性が高い状態です。":"合計の合格率が等しくなりました。"}
$("a-share")?.addEventListener("input",simulate);$("b-share")?.addEventListener("input",simulate);simulate();
// Week 8. Validate against the exact published CSV snapshot embedded by build.py.
const readingForm=$("reading-form");
if(readingForm){
 const ref=JSON.parse($("weather-reference").textContent), key="joho2027-weather-v1";
 const fields=Object.fromEntries(["date","temp","precip"].map(k=>[k,readingForm.elements.namedItem(k)]));
 const rows=[], clean=r=>Array.isArray(r)&&r.length===3&&Object.hasOwn(ref,r[0])&&r[1]===ref[r[0]][0]&&r[2]===ref[r[0]][1];
 let storageOK=true, exported=false;
 try{const saved=JSON.parse(localStorage.getItem(key)||"[]");if(Array.isArray(saved))for(const r of saved){if(clean(r)&&!rows.some(x=>x[0]===r[0])&&rows.length<3)rows.push(r)}}catch{storageOK=false}
 const feedback=(msg,error=false)=>{const f=$("reading-feedback");f.textContent=msg;f.className=error?"reading-error":"reading-ok"};
 function persist(){try{localStorage.setItem(key,JSON.stringify(rows));storageOK=true}catch{storageOK=false}
 $("reading-storage").textContent=storageOK?"記録はこのブラウザに自動保存されます。共用PCではCSV保存後、「記録を全て消す」を押してください。":"このブラウザでは記録を長期保存できません。ページを閉じたり再読み込みする前にCSVを保存してください。";}
 function render(){
  const tbody=$("reading-rows");tbody.replaceChildren();
  rows.forEach((r,i)=>{const tr=document.createElement("tr");r.forEach(v=>{const td=document.createElement("td");td.textContent=v;tr.append(td)});
   const td=document.createElement("td"),button=document.createElement("button");button.type="button";button.textContent="削除";button.setAttribute("aria-label",r[0]+" の記録を削除");
   button.addEventListener("click",()=>{rows.splice(i,1);exported=false;persist();render();feedback("記録を削除しました。必要ならもう一度入力してください。");fields.date.focus()});td.append(button);tr.append(td);tbody.append(tr)});
  $("reading-add").disabled=rows.length===3;$("export-reading").disabled=rows.length!==3;$("clear-reading").disabled=!rows.length;
  $("reading-info").textContent=rows.length+"/3日分を照合済み。"+(rows.length===3?"CSVを保存できます。":"異なる日付をあと"+(3-rows.length)+"日入力してください。");
 }
 function fail(msg,field){feedback(msg,true);if(field){field.setAttribute("aria-invalid","true");field.focus()}}
 for(const e of Object.values(fields))e.addEventListener("input",()=>{e.removeAttribute("aria-invalid");feedback("")});
 readingForm.addEventListener("submit",e=>{
  e.preventDefault();for(const el of Object.values(fields))el.removeAttribute("aria-invalid");
  if(rows.length>=3){fail("すでに3日分あります。変更したい場合は記録を削除してください。");return}
  const date=fields.date.value,temp=fields.temp.value.trim(),precip=fields.precip.value.trim();
  if(!Object.hasOwn(ref,date)){fail("観測日を2025年1月1日〜31日の範囲で選んでください。",fields.date);return}
  if(rows.some(r=>r[0]===date)){fail("その観測日はすでに登録されています。異なる日付を選ぶか、登録済みの行を削除してください。",fields.date);return}
  if(!/^-?\d+\.\d$/.test(temp)){fail("平均気温は半角数字・小数1桁で入力してください（負の値はマイナスを付けます）。",fields.temp);return}
  if(!/^(?:\d+\.\d|--)$/.test(precip)){fail("降水量は半角の非負の小数1桁、または半角ハイフン2つ（--）で入力してください。0.0は0に省略しません。",fields.precip);return}
  const expected=ref[date];
  if(temp!==expected[0]||precip!==expected[1]){
    if(temp!==expected[0])fields.temp.setAttribute("aria-invalid","true");
    if(precip!==expected[1])fields.precip.setAttribute("aria-invalid","true");
    fail("配布CSVの同じ日付と照合してください。原表と一致しない項目："+[temp!==expected[0]?"平均気温":null,precip!==expected[1]?"降水量":null].filter(Boolean).join("・")+"。",temp!==expected[0]?fields.temp:fields.precip);return
  }
  rows.push([date,temp,precip]);exported=false;persist();render();
  readingForm.reset();feedback("原表と一致しました。"+(rows.length===3?"3日分が揃いました。CSVを保存してください。":"次の日付を選んでください。"));
  if(rows.length<3)fields.date.focus();else $("export-reading").focus()
 });
 $("clear-reading").addEventListener("click",()=>{if(!confirm("記録3日分（または途中の記録）を消しますか？ 保存済みCSVは消えません。"))return;rows.length=0;exported=false;persist();render();feedback("記録を全て消しました。");fields.date.focus()});
 $("export-reading").addEventListener("click",()=>{
  if(rows.length!==3)return;const quote=v=>'"'+String(v).replaceAll('"','""')+'"';
  const csv="\ufeff"+[["date","mean_C","precip_mm_original"],...rows].map(r=>r.map(quote).join(",")).join("\r\n");
  const url=URL.createObjectURL(new Blob([csv],{type:"text/csv;charset=utf-8"}));const a=document.createElement("a");a.href=url;a.download="sapporo-transcribed.csv";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);exported=true;feedback("CSVのダウンロードを開始しました。保存先を確認し、メモ帳で開いて3行を原表と照合してください。ExcelでCSVを上書き保存しないでください。")
 });
 window.addEventListener("beforeunload",e=>{if(!storageOK&&rows.length&&!exported){e.preventDefault();e.returnValue=""}});
 persist();render();
}

// Self-checks are local study notes, never submissions or scores.
let checks={};
try { const c=JSON.parse(localStorage.getItem("joho2027-checks")||"{}");if(c&&typeof c==="object"&&!Array.isArray(c))checks=c; } catch {}
document.querySelectorAll("[data-check]").forEach(el=>{
  el.checked=checks[el.dataset.check]===true;
  el.addEventListener("change",()=>{
    checks[el.dataset.check]=el.checked;
    try {localStorage.setItem("joho2027-checks",JSON.stringify(checks));}catch{}
  });
});

// Deep links to an example or reference inside a disclosure should reveal it.
function revealReference() {
  if (!location.hash) return;
  let id;
  try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
  const target = document.getElementById(id);
  if (!target) return;
  let parent = target.parentElement, changed = false;
  while (parent) {
    if (parent.tagName === 'DETAILS' && !parent.open) { parent.open = true; changed = true; }
    parent = parent.parentElement;
  }
  if (changed) requestAnimationFrame(() => target.scrollIntoView({block:'start'}));
}
window.addEventListener('hashchange', revealReference);
// Reopen a previously collapsed target even when the same hash is clicked again.
document.addEventListener('click', (event) => {
  const a = event.target.closest('a[href^="#"]');
  if (a && a.hash === location.hash) revealReference();
});
revealReference();

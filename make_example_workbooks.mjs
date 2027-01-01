// 🔴 このスクリプトはもう動かない。
// `@oai/artifact-tool` は npm に存在せず（404）、手元では入れられないため、
// 完成見本を作り直せなかった。同じ仕様を openpyxl で書き直した
// `make_example_workbooks.py` を使うこと。出力は公開済みの9冊と中身が一致する
// （`check_example_workbooks.py` で確認できる）。
// このファイルは、もとの作りを残すために置いてある。
import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.argv[2], out=path.join(root,'docs/examples');
const specs=JSON.parse(await fs.readFile(path.join(root,'example_workbooks.json'),'utf8'));
const content=JSON.parse(await fs.readFile(path.join(root,'example_content.json'),'utf8'));
const letter=i=>String.fromCharCode(65+i);
async function make(i,spec){
 const w=Workbook.create({defaultFont:'Helvetica Neue'});
 const sheets={};
 for(const s of spec.sheets)sheets[s.name]=w.worksheets.add(s.name);
 for(const s of spec.sheets){
  const sheet=sheets[s.name], n=Math.max(...s.rows.map(r=>r.length)), rows=s.rows.map(r=>Array.from({length:n},(_,j)=>r[j]??null));
  sheet.getRangeByIndexes(0,0,rows.length,n).values=rows;
  for(const [cell,val] of Object.entries(s.extra||{}))sheet.getRange(cell).values=[[val]];
  for(const [cell,f] of Object.entries(s.formulas))sheet.getRange(cell).formulas=[[f]];
  const area=sheet.getUsedRange();area.format.font={name:'Helvetica Neue',size:10};area.format.verticalAlignment='center';
  sheet.getRangeByIndexes(0,0,1,n).format.fill='#E8EFF3';sheet.getRangeByIndexes(0,0,1,n).format.font={name:'Helvetica Neue',size:10,bold:true,color:'#233B50'};
  for(let j=0;j<n;j++){
   const len=Math.max(...rows.map(r=>String(r[j]??'').length));
   const col=sheet.getRange(`${letter(j)}:${letter(j)}`);
   col.format.columnWidth=Math.min(52,Math.max(16,len*1.5+3));
   if(len>24){let a=sheet.getRangeByIndexes(1,j,Math.max(1,rows.length-1),1);a.format.wrapText=true;}
  }
  // Task examples use row 1 as the header to match lesson cell addresses.
  sheet.freezePanes.freezeRows(1);sheet.showGridLines=true;
  if(i==='1'&&s.name==='比較表'){
   for(const [c,width] of Object.entries({A:38,B:25,C:18,D:20,E:16,F:40}))sheet.getRange(c+':'+c).format.columnWidth=width;
   sheet.getRange('A1:F4').format.wrapText=true;
   sheet.getRange('A1:F4').format.rowHeight=32;
   sheet.getRange('B6:B8').format.wrapText=true;
   sheet.getRange('B6:B8').format.rowHeight=40;
  }
  if(i==='13'&&s.name==='分類'){sheet.getRange('M2:M7').setNumberFormat('0.0%');sheet.getRange('N:N').format.columnWidth=25}
  if(i==='12'&&s.name==='集計'){sheet.getRange('F2:G6').setNumberFormat('0.0%');sheet.getRange('J2:L3').setNumberFormat('0.0%')}
  if(i==='10'&&s.name==='加工'){sheet.getRange('F2:F11').setNumberFormat('0.00');sheet.getRange('I:I').format.columnWidth=20}
  for (const c of s.charts||[]){
   let chart;
   if(c.type==='combo'){
    chart=sheet.charts.add('bar',sheet.getRange(c.range));chart.barOptions={direction:'column',grouping:'clustered'};chart.series.items[0].fill='#233B50';chart.series.items[1].fill='#336B87';chart.yAxis={min:0,max:100};chart.hasLegend=true;
    // Native combo chart grouping and secondary axes are inserted after export.
   } else {
    chart=sheet.charts.add(c.type,sheet.getRange(c.range));chart.barOptions={direction:'column',grouping:'clustered'};chart.series.items[0].fill='#336B87';chart.hasLegend=false;
    chart.yAxis={min:c.min,max:c.max,numberFormatCode:'0.0',numberFormatSourceLinked:false};chart.xAxis={axisType:'textAxis'};
   }
   chart.setPosition(...c.pos);chart.title=c.title;chart.titleTextStyle.fontSize=12;
  }
 }
 if(spec.pivot){
  const data=sheets['原データ'],p=w.worksheets.add('ピボットテーブル');
  const pivot=p.pivotTables.add('TitanicExample',data.getRange('A1:E33'),p.getRange('A1'));
  pivot.rowHierarchies.add(pivot.hierarchies.getItem('Class'));
  pivot.columnHierarchies.add(pivot.hierarchies.getItem('Sex'));pivot.columnHierarchies.add(pivot.hierarchies.getItem('Survived'));
  let f=pivot.dataHierarchies.add(pivot.hierarchies.getItem('Freq'));f.summarizeBy='Sum';f.name='人数の合計';
  pivot.layout.layoutType='Tabular';
  console.log('pivot data',JSON.stringify(pivot.layout.getDataBodyRange().values));
 }
 const sources=w.worksheets.add('出典・確認');
 sources.getRange('A1:B1').values=[['出典','URL']];
 sources.getRangeByIndexes(1,0,content[i].sources.length,2).values=content[i].sources;
 let row=content[i].sources.length+3;
 sources.getRange(`A${row}:B${row}`).values=[['使用条件','別題材の教材用見本。提出は自分のデータで行う。']];
 sources.getRange('A:A').format.columnWidth=30;sources.getRange('B:B').format.columnWidth=65;
 sources.getRange('B:B').format.wrapText=true;
 sources.getRange('A1:B1').format.fill='#E8EFF3';
 w.recalculate();
 if(i==='10') console.log('10',sheets['加工'].getRange('J2:J6').values);
 if(i==='12') console.log('12',sheets['集計'].getRange('F2:G6').values,sheets['集計'].getRange('K2:L3').values);
 if(i==='13') console.log('13',sheets['分類'].getRange('L2:M7').values);
 if(i==='14') console.log('14',sheets['分析'].getRange('B2:B3').values);
 const x=await SpreadsheetFile.exportXlsx(w);await x.save(path.join(out,`week${i.padStart(2,'0')}-example.xlsx`));
 console.log('saved',i);
}
for(const [i,spec] of Object.entries(specs)){if(process.argv[3] && process.argv[3]!==i)continue;try{await make(i,spec)}catch(e){console.error('FAILED',i,e.stack);process.exitCode=1}}

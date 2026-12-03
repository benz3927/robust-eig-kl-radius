import fs from 'node:fs/promises';
import {PresentationFile,FileBlob} from '@oai/artifact-tool';
const root='/Users/ben/Documents/GitHub/robust-eig-kl-radius';
const p=await PresentationFile.importPptx(await FileBlob.load(process.env.REIG_REVIEW_INPUT||root+'/presentation/output/Q01_Final_Project.pptx'));
const snap=await p.inspect({kind:'textbox',maxChars:100000});
const aliases={
'Our rule: ε = 1/(2N).':['Our rule: ε at most 1/(2N), and usually equal to it.'],
'With ε = 1/(2N), every term goes to 0 as N grows.':['With ε at most 1/(2N), every term goes to 0 as N grows.'],
'Proved: ε = 1/(2N) is consistent.':['Proved: any ε up to 1/(2N) is consistent.']};
function replace(n,oldText,newText){
 const candidates=[oldText,...(aliases[oldText]||[])];
 for(const value of candidates){const a=snap.records.filter(x=>x.slideIndex===n-1&&x.kind==='textbox'&&x.text?.includes(value));if(a.length===1){p.resolve(a[0].id).text.replace(value,newText);return;}}
 if(snap.records.some(x=>x.slideIndex===n-1&&x.text?.includes(newText)))return;
 throw Error('Source changed: review required on slide '+n+' for '+oldText);
}
replace(3,'EIG: how much an experiment ξ teaches us, on average.','EIG: expected learning about the unknown parameter θ.');
replace(3,'Robust EIG: the worst case over priors near ours.','p is our prior over θ; q is another possible prior.');
replace(3,'ε = 0 is plain EIG. Large ε is too cautious.','REIG takes the worst affine information score near p.');
replace(3,'Go & Isaac (2022) leave the choice of ε open.','ε sets the allowed change in prior. The ball is a sketch.');
replace(7,'Penalizing noisy scores corrects that.','A small penalty can reduce that selection error.');
replace(7,'Our rule: ε = 1/(2N).','The data choose λ̂. The cap shrinks with N.');
replace(8,'K experiments, scores in a range of length R, probability at least 1 − δ.','Assume finite K, exact evidence, and independent bounded unbiased scores.');
replace(8,'With ε = 1/(2N), every term goes to 0 as N grows.','With ε ≤ 1/(2N) and vanishing numerical error, the bound tends to zero.');
replace(8,'So the chosen experiment approaches the best one.','R is the score range; δ is the failure probability.\nThe chosen experiment approaches the best information gain.');
replace(9,'Same samples and cost for every rule.','Same traces; stated likelihood-cost convention.');
replace(9,'2.5% less regret than ε = 0.','2.5% lower mean regret on this fixed mixture.');
replace(11,'Proved: no ε helps on every problem.','Proved: no strict improvement on every problem.');
replace(11,'Proved: ε = 1/(2N) is consistent.','Proved under stated assumptions: the capped rule is consistent.');
replace(11,'Real model: ε helps more, but our rule is not the best ε.','Drug-model pilot: a radius helps, but fixed choices do better.');
replace(11,'A restricted answer to Q01. Choosing ε on a new problem is still open.','A restricted solution candidate. Reliable calibration on new problems remains open.');
async function swap(n,i,file){const b=await fs.readFile(root+'/presentation/figures_reviewed/'+file);p.slides.items[n-1].images.items[i].replace({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:'image/png',fit:'contain',alt:file});}
await swap(2,1,'m_ben.png');await swap(6,0,'f_ab.png');await swap(7,0,'f_lucky.png');await swap(7,1,'m_rule.png');await swap(9,0,'f_exp20.png');
const notes=JSON.parse(await fs.readFile(root+'/presentation/rutgers_review_notes.json','utf8'));
for(const n of [3,7,8,9,11])p.slides.items[n-1].speakerNotes.text=notes[n-1];
for(let n=1;n<=p.slides.items.length;n++){const im=await p.export({slide:p.slides.items[n-1],format:'png',scale:1});await fs.writeFile(root+`/presentation/.build/rutgers-reviewed-${n}.png`,new Uint8Array(await im.arrayBuffer()));}
await (await PresentationFile.exportPptx(p)).save(root+'/presentation/.build/rutgers-reviewed-candidate.pptx');console.log('Reviewed copy generated; original open deck untouched.');

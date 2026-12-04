// One canonical authoring path. build.py supplies the bundled runtime and paths.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {PresentationFile,FileBlob} from '@oai/artifact-tool';
const dir=process.env.REIG_PRESENTATION_DIR||path.dirname(fileURLToPath(import.meta.url));
const root=path.dirname(dir), read=async p=>JSON.parse(await fs.readFile(p,'utf8'));
const content=await read(path.join(dir,'content.json'));
const template=path.join(dir,content.template);
const templateBytes=await fs.readFile(template);
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
if(sha(templateBytes)!==content.template_sha256)throw Error('Layout changed. Run build.py --capture after intentionally editing the final deck, or restore assets/layout.pptx.');
const presentation=await PresentationFile.importPptx(await FileBlob.load(template));
if(presentation.slides.items.length!==content.slides)throw Error('Unexpected template slide count');
const snapshot=await presentation.inspect({kind:'textbox',maxChars:150000});
for(const entry of content.texts){
 const matches=snapshot.records.filter(x=>x.slideIndex===entry.slide-1&&x.name===entry.name&&x.text===entry.source_text);
 if(matches.length!==1)throw Error(`Ambiguous or changed source: slide ${entry.slide}, ${entry.name}`);
 if(entry.text===entry.source_text)continue;
 const from=entry.source_text.split('\n'),to=entry.text.split('\n');
 if(from.length!==to.length)throw Error(`Keep paragraph count for ${entry.name}, or update the layout with --capture`);
 const target=presentation.resolve(matches[0].id);
 for(let i=0;i<from.length;i++)if(from[i]!==to[i]){if(!from[i])throw Error('Edit an empty paragraph in PowerPoint then capture the layout');target.text.replace(from[i],to[i]);}
}
const imageMap={4:['m_cons.png','m_ben.png'],3:['f_ball.png','m_eig.png','m_reig.png'],7:['f_ab.png','m_ab.png'],8:['f_lucky.png','m_rule.png'],9:['m_bound.png'],10:['f_exp20.png'],11:['f_pk.png']};
for(const [number,names] of Object.entries(imageMap)){
 const slide=presentation.slides.items[Number(number)-1];
 if(slide.images.items.length!==names.length)throw Error(`Image layout changed on slide ${number}`);
 for(let i=0;i<names.length;i++){const b=await fs.readFile(path.join(dir,'figures',names[i]));slide.images.items[i].replace({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:'image/png',alt:names[i],fit:'contain'});}
}
const csv=(await fs.readFile(path.join(root,'results/15_confirmation_summary.csv'),'utf8')).trim().split(/\r?\n/).map(x=>x.split(','));
const exp15=csv.slice(1).map(row=>Object.fromEntries(csv[0].map((key,i)=>[key,row[i]])));
const exp20=await read(path.join(root,'results/20_fixed_class/confirmation.json'));
function setNumber(slide,row,col,value){
 const table=presentation.slides.items[slide-1].tables.items[0];
 if(!table)throw Error(`Missing native table on slide ${slide}`);
 const original=content.tables.find(x=>x.slide===slide&&x.index===0).source_values[row][col];
 if(value!==original)table.getCell(row,col).text.replace(original,value);
}
const signed=(v,d)=>`${Number(v)>=0?'+':''}${Number(v).toFixed(d)}`;
for(let i=0;i<4;i++){
 const r15=exp15.find(x=>Number(x.comparator_eps)===[0,.01,.05,.2][i]);if(!r15)throw Error('Missing Exp15 comparator');
 setNumber(6,i+1,1,signed(r15.mean_gain,6));setNumber(6,i+1,2,Number(r15.one_sided_z).toFixed(2));
 const r20=exp20.primary[['zero','fixed 0.01','fixed 0.05','fixed 0.2'][i]];
 setNumber(10,i+1,1,signed(r20.gain,6));setNumber(10,i+1,2,r20.z.toFixed(1));
}
const notes=await read(path.join(dir,'speaker_notes.json'));
if(notes.length!==content.slides)throw Error('One notes entry per slide required');
const {makeSpeakerNotesParagraphs}=await import(pathToFileURL(path.join(process.env.REIG_PRESENTATIONS_SKILL_DIR,'container_tools/artifact_tool_utils.mjs')).href);
notes.forEach((text,i)=>{const [spoken,source='']=text.split('\nSources:\n');presentation.slides.items[i].speakerNotes.text=makeSpeakerNotesParagraphs({cues:[spoken],sources:source.split('\n').filter(Boolean)});});
const run=path.join(dir,'.build','runs',`${Date.now()}-${crypto.randomUUID().slice(0,8)}`);
await fs.mkdir(path.join(run,'slides'),{recursive:true});await fs.mkdir(path.join(run,'validated'));
const candidate=path.join(run,'candidate.pptx');await (await PresentationFile.exportPptx(presentation)).save(candidate);
for(let i=0;i<content.slides;i++){const im=await presentation.export({slide:presentation.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(run,'slides',`${i+1}.png`),new Uint8Array(await im.arrayBuffer()));}
const skill=process.env.REIG_PRESENTATIONS_SKILL_DIR;if(!skill)throw Error('Missing presentations skill runtime');
const {finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const result=await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath:path.join(run,'validated','Q01_Final_Project.pptx'),pythonExecutable:process.env.REIG_RUNTIME_PYTHON,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--cover-role','preserve','--validate-bullet-geometry','--require-native-table-slide','6','--require-native-table-slide','10'],sourcePresentationPath:template,explicitTotalSlideCount:12,requiredNativeTableOwnerSlides:[6,10],requiredNativeChartOwnerSlides:[],fontPolicy:{basis:'reference',families:['Source sans 3','PT serif'],referencePath:template,referenceSha256:sha(templateBytes)},verifyArtifactToolImport:true,receiptPath:path.join(run,'validation.json')});
const record={...result,slides_dir:path.join(run,'slides'),template_sha256:sha(templateBytes),check_only:process.env.REIG_CHECK_ONLY==='1'};
await fs.writeFile(path.join(dir,'.build','last_build.json'),JSON.stringify(record,null,2)+'\n');
if(!record.check_only){const output=path.join(dir,'output','Q01_Final_Project.pptx');try{await fs.access(path.join(dir,'output','~$Q01_Final_Project.pptx'));throw Error('Close the final deck in PowerPoint before replacing it. Use --check meanwhile.');}catch(e){if(e.code!=='ENOENT')throw e;}await fs.copyFile(result.finalPath,output);}
console.log(JSON.stringify({check_only:record.check_only,validated_file:result.finalPath,slides:12,receipt:result.receiptPath}));

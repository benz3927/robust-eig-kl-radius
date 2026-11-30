// Run with the bundled Node runtime; set RUNTIME_NODE_MODULES to its packages.
import {finalizePresentation} from '/Users/ben/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs';
import fs from 'node:fs/promises';
import crypto from 'node:crypto';
const root=process.env.REIG_PROJECT_ROOT||'/Users/ben/Documents/GitHub/robust-eig-kl-radius';
const skill='/Users/ben/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations';
const referencePath=root+'/presentation/output/Q01_Final_Project_Revised.pptx';
const referenceSha256=crypto.createHash('sha256').update(await fs.readFile(referencePath)).digest('hex');
const tables=[8,11,12];
const result=await finalizePresentation({workspaceDir:root,candidatePath:root+'/presentation/.build/candidate.pptx',finalPath:process.env.REIG_FINAL_PPTX||root+'/presentation/output/Q01_Final_Project_Current.pptx',pythonExecutable:'/Users/ben/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit',...tables.flatMap(x=>['--require-native-table-slide',String(x)])],explicitTotalSlideCount:21,requiredNativeTableOwnerSlides:tables,requiredNativeChartOwnerSlides:[],fontPolicy:{basis:'reference',families:['Arial'],referencePath,referenceSha256},verifyArtifactToolImport:true,receiptPath:process.env.REIG_VALIDATION_RECEIPT||root+'/presentation/.build/current-final-validation.json'});
console.log(JSON.stringify(result));

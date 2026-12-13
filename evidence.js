import {byId} from './roles.js';
export function buildEvidence(j,all){return {...j.inputEvidence,sourceDrafts:all.filter(x=>x.workflowId===j.workflowId&&x.step<j.step&&x.state==='done').sort((a,b)=>a.step-b.step).map(x=>({jobId:x.id,step:x.step,role:byId[x.role].name,draft:Array.from(x.output||'').slice(0,2100).join('')}))};}
export function dependencyStatus(j,all){const prior=all.filter(x=>x.workflowId===j.workflowId&&x.step<j.step);return prior.some(x=>x.state==='failed')?'blocked':prior.length!==j.step-1||prior.some(x=>x.state!=='done')?'waiting':'ready';}

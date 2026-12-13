import {messagesFor} from './roles.js';
const base='https://cdn.jsdelivr.net/npm/@wllama/wllama@3.8.1/esm/';
const modelURL='https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf';
let model;
self.onmessage=async ({data:job})=>{try{
 if(!model){postMessage({type:'phase',value:'loading'}); const {Wllama}=await import(base+'index.js'); model=new Wllama({default:base+'wasm/wllama.wasm'}); await model.loadModelFromUrl(modelURL,{n_ctx:8192,n_threads:1,n_gpu_layers:0,useCache:true,progressCallback:({loaded,total})=>postMessage({type:'progress',loaded,total})});}
 postMessage({type:'phase',value:'writing'});let text='';const stream=await model.createChatCompletion({messages:messagesFor(job),max_tokens:450,temperature:0.2,stream:true});for await(const chunk of stream){const token=chunk.choices?.[0]?.delta?.content;if(token){text+=token;postMessage({type:'token',text});}} if(!text.trim())throw Error('Model returned an empty draft');postMessage({type:'done',text});
 }catch(e){model=undefined;postMessage({type:'error',error:String(e?.message||e)});}};

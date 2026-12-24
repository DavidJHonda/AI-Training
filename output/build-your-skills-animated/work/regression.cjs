const {spawn}=require('node:child_process');
const server=spawn('python3',['scripts/serve-site.py','--built','--port','18948'],{stdio:'ignore'});
async function test(name){
 const child=spawn(process.execPath,['scripts/test_'+name+'.cjs'],{env:{...process.env,BASE_URL:'http://127.0.0.1:18948'},stdio:'inherit'});
 return new Promise(resolve=>child.once('exit',code=>resolve(code)));
}
Promise.all(['local_captions','start_smarter_transcripts'].map(test)).then(codes=>{if(codes.some(c=>c!==0))process.exitCode=1;}).finally(()=>server.kill());

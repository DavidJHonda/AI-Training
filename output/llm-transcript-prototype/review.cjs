const {spawnSync}=require('node:child_process')
for(const name of ['capture','inspect','qa']){
 const r=spawnSync(process.execPath,[__dirname+'/'+name+'.cjs'],{stdio:'inherit'})
 if(r.status)process.exitCode=1
}

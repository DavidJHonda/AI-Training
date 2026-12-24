const {spawn}=require('child_process'),server=spawn('python3',['scripts/serve-site.py','--port','18963'],{stdio:'ignore'});
setTimeout(()=>{const check=spawn(process.execPath,['scripts/test_phone_reading_wave_ten.cjs'],{stdio:'inherit',env:{...process.env,BASE_URL:'http://127.0.0.1:18963'}});check.on('exit',code=>{server.kill();process.exitCode=code});},600)

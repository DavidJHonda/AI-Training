from make import assemble, folder, root
import runpy
from urllib.parse import urlsplit
server=runpy.run_path(str(root/'scripts/serve-site.py'))
Handler=server['Handler']
Handler.__init__.__globals__['ROOT']=root/'course-dist'
class Preview(Handler):
    def do_GET(self):
        url=urlsplit(self.path)
        if url.path=='/phone.html':
            text=(folder/'phone.html').read_text()
        elif url.path in ('/','/lesson.html','/course/whats-an-llm'):
            text=assemble()
            if url.path!='/course/whats-an-llm':
                text=text.replace('function getSampleSection(location) {','function getSampleSection(location) { return "aihistory";')
                text=text.replace('</body>', '<script>\n'+(folder/'demo.js').read_text()+'\n</script></body>')
        else:
            return super().do_GET()
        data=text.encode()
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=UTF-8')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def log_message(self,*args): pass
server['CourseServer'](('127.0.0.1',18963),Preview).serve_forever()

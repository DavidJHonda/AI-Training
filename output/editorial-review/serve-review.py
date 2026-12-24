"""Local-only screening room with seeking and no directory listings."""
import runpy
from pathlib import Path
from urllib.parse import urlsplit
review = Path(__file__).resolve().parent
root = review.parents[1]
course = runpy.run_path(str(root/'scripts/serve-site.py'))
class ScreeningRoom(course['Handler']):
    def allowed(self):
        addr=urlsplit(self.path)
        if self.headers.get('Host') not in ('127.0.0.1:18974', 'localhost:18974'):
            self.send_error(403)
            return False
        if addr.path=='/':
            self.send_response(302)
            self.send_header('Location','/output/editorial-review/index.html?lesson=10')
            self.end_headers()
            return False
        p=Path(self.translate_path(self.path)).resolve()
        if p.is_file() and (
            p==review/'index.html' or
            (p.parent==review and p.name.endswith('-visuals.html')) or
            (p.parent==review/'transcripts' and p.suffix=='.txt') or
            (p.suffix in ('.mp4','.wav','.vtt') and (review in p.parents or root/'course-assets' in p.parents))
        ):return True
        self.send_error(404)
        return False
    def do_GET(self):
        if self.allowed():super().do_GET()
    def do_HEAD(self):
        if self.allowed():super().do_HEAD()
    def log_message(self,*args):pass
if __name__=='__main__':
    course['CourseServer'](('127.0.0.1',18974),ScreeningRoom).serve_forever()

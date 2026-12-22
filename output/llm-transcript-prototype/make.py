from pathlib import Path
from base64 import b64encode
folder=Path(__file__).resolve().parent
root=folder.parents[1]
def assemble():
    html=(root/'index.html').read_text()
    def insert(marker, text):
        nonlocal html
        assert html.count(marker)==1,marker
        html=html.replace(marker, text+'\n'+marker)
    insert('  .lesson-reading{margin:0 0 28px}', (folder/'transcript.css').read_text())
    insert('function WatchPlayer(props) {', (folder/'transcript.js').read_text())
    insert('  return E("div", { style: { marginBottom: 28 } },\n    E("div", { style: { position: "relative", width: "100%", aspectRatio: "16 / 9"', '''  if (v === LESSON_VIDEOS.aihistory) {
    return E(ReadAlongPlayer, { key:v.src, video:v, player:player, credit:caption });
  }''')
    return html
if __name__=='__main__':
    html=assemble()
    # File previews use local relative paths and an inline copy of the same VTT.
    captions=b64encode((root/'course-assets/whats-an-llm/whats-an-llm.en.vtt').read_bytes()).decode()
    html=html.replace('<base id="course-base" href="/">','<base id="course-base" href="../../">')
    html=html.replace('new URL("./", location.href).href;', 'new URL("../../", location.href).href;',1)
    html=html.replace('function getSampleSection(location) {','function getSampleSection(location) {\n  if (location.protocol === "file:") return "aihistory";')
    html=html.replace('function captionSource(video) {','function captionSource(video) {\n  if (location.protocol === "file:" && video === LESSON_VIDEOS.aihistory) return "data:text/vtt;base64,'+captions+'";')
    html=html.replace('</body>', '<script>\n'+(folder/'demo.js').read_text()+'\n</script></body>')
    (folder/'lesson.html').write_text(html)

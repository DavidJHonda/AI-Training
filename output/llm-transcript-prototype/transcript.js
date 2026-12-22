// Join short, adjacent captions into readable, seekable sentences while keeping
// sound cues and answer reveals separate. Leave the browser's CC track alone.
function transcriptSentences(vtt) {
  const blocks = vtt.trim().split(/\r?\n\r?\n/);
  if (blocks.shift() !== "WEBVTT" || !blocks.length) throw new Error("Invalid transcript");
  const seconds = s => s.split(":").reduce((total, part) => total * 60 + Number(part), 0);
  const lines = [];
  for (const block of blocks) {
    const [timing, ...words] = block.split(/\r?\n/);
    const [start, end] = timing.split(" --> ").map(seconds);
    const text = words.join(" ").trim();
    if (!(start >= 0 && end > start && text)) throw new Error("Invalid cue");
    const prev = lines[lines.length - 1];
    if (prev && prev.text.length + text.length < 116 && !/[.?!…\]]["”]?$/.test(prev.text) && !text.startsWith("[") && start - prev.end < .45) {
      prev.text += " " + text;
      prev.end = end;
    } else {
      lines.push({ start, end, text });
    }
  }
  return lines;
}

function ReadAlongPlayer({ video, player, credit }) {
  const E = React.createElement;
  const film = useRef(null), list = useRef(null), panel = useRef(null);
  const [open, setOpen] = useState(false);
  const [lines, setLines] = useState(null);
  const [problem, setProblem] = useState("");
  const [active, setActive] = useState(-1);
  const [follow, setFollow] = useState(true);
  const [focusIndex, setFocusIndex] = useState(0);
  const expectedScroll = useRef(0);
  const media = () => film.current.querySelector("video");

  useEffect(() => {
    if (!open || lines) return;
    const controller = new AbortController();
    fetch(captionSource(video), { signal:controller.signal })
      .then(r => { if (!r.ok) throw new Error(); return r.text(); })
      .then(text => { if (!controller.signal.aborted) setLines(transcriptSentences(text)); })
      .catch(() => {
        if (!controller.signal.aborted) setProblem("Transcript unavailable. Close and reopen to try again.");
      });
    return () => controller.abort();
  }, [open, lines, video.src]);

  useEffect(() => {
    if (!open || !lines) return;
    const node = media();
    function sync() {
      const now = node.currentTime;
      const index = lines.findIndex((line, i) =>
        now >= line.start && now < Math.min(line.end + .12, lines[i+1]?.start ?? line.end));
      setActive(index);
    }
    sync();
    const events = ["timeupdate","seeking","seeked","ended"];
    events.forEach(name => node.addEventListener(name, sync));
    return () => events.forEach(name => node.removeEventListener(name, sync));
  }, [open, lines]);

  // Scroll only the transcript, never the whole lesson, during playback.
  useEffect(() => {
    if (!open || !lines || !follow) return;
    const viewport = list.current;
    const align = () => {
      const row = viewport.querySelector('[aria-current="true"]');
      if (!row) {
        if (media().currentTime < lines[0].start) viewport.scrollTop = expectedScroll.current = 0;
        return;
      }
      const spare = Math.max(0, viewport.clientHeight - row.offsetHeight);
      // Keep the preceding sentence in view when it fits, without clipping the current one.
      const before = row.previousElementSibling.offsetHeight;
      const above = before + 7 <= spare * .63 ? before + 7 : Math.round(spare * .40);
      viewport.scrollTop = row.offsetTop - above;
      expectedScroll.current = viewport.scrollTop;
      if (!viewport.contains(document.activeElement)) setFocusIndex(active);
    };
    align();
    const resize = new ResizeObserver(align);
    resize.observe(viewport);
    return () => resize.disconnect();
  }, [open, active, follow, lines]);

  function toggle(event) {
    const expanded = event.currentTarget.open;
    setOpen(expanded);
    setProblem("");
    if (expanded) setFollow(true);
    requestAnimationFrame(() => {
      if (!panel.current) return;
      const pair = film.current.parentNode;
      const bottom = expanded ? panel.current.getBoundingClientRect().bottom : pair.getBoundingClientRect().bottom;
      const top = pair.getBoundingClientRect().top;
      if (top < 70 || bottom > window.innerHeight - 12) {
        const margin = Math.max(70, Math.min(115, window.innerHeight - (bottom - top) - 14));
        window.scrollBy({top:top - margin, behavior:"instant"});
      }
    });
  }

  function seek(index) {
    const node = media();
    setFollow(true);
    setProblem("");
    setFocusIndex(index);
    setActive(index);
    node.currentTime = lines[index].start;
    node.play().catch(error => {
      if (error.name !== "AbortError") setProblem("Press Play on the video to continue.");
    });
  }

  function browse(event, index) {
    const next = {ArrowUp:index-1, ArrowDown:index+1, Home:0, End:lines.length-1}[event.key];
    if (next === undefined) return;
    event.preventDefault();
    setFollow(false);
    const i = Math.max(0, Math.min(next, lines.length-1));
    setFocusIndex(i);
    const item = list.current.querySelectorAll(".ra-line")[i];
    item.focus({preventScroll:true});
    const area = list.current;
    if (item.offsetTop < area.scrollTop) area.scrollTop = item.offsetTop;
    else if (item.offsetTop + item.offsetHeight > area.scrollTop + area.clientHeight)
      area.scrollTop = item.offsetTop + item.offsetHeight - area.clientHeight;
  }

  function stamp(t) {
    return Math.floor(t/60) + ":" + String(Math.floor(t%60)).padStart(2,"0");
  }

  const icon = (path, cls) => E("svg", {className:cls, "aria-hidden":true, width:19, height:19,
    viewBox:"0 0 24 24", fill:"none", stroke:"currentColor", strokeWidth:1.9, strokeLinecap:"round", strokeLinejoin:"round"},
    E("path", {d:path}));
  return E("div", {className:"read-along"},
    E("div", {className:"ra-pair"},
      E("div", {className:"ra-film", ref:film}, React.cloneElement(player, {playsInline:true})),
      E("div", {className:"ra-credit"}, credit),
      E("details", {className:"video-transcript ra-panel no-print", ref:panel, onToggle:toggle},
        E("summary", {"aria-label":(open ? "Close video transcript" : "Video transcript") + " — " + video.title},
          icon("M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1ZM7 8h10M7 12h10M7 16h6","ra-icon"),
          E("span",{className:"ra-folded"},"Show transcript"),
          icon("M6 6l12 12M6 18 18 6","ra-close ra-expanded")),
        E("div",{className:"ra-heading", "aria-hidden":true},
          icon("M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1ZM7 8h10M7 12h10M7 16h6","ra-icon"), "Transcript"),
        E("button", {className:"ra-follow", type:"button", role:"switch", "aria-checked":follow,
          onClick:() => setFollow(!follow)}, "Auto-scroll", E("span",{"aria-hidden":true})),
        E("div",{className:"ra-hint"},"Select a line to play from there."),
        E("div", {className:"ra-lines", ref:list, role:"region", "aria-label":"Timed transcript",
          "aria-describedby":"ra-help", tabIndex:0,
          onScroll:event => {
            if (Math.abs(event.currentTarget.scrollTop - expectedScroll.current) > 1) setFollow(false);
          }},
          E("span",{id:"ra-help",className:"welcome-opening-board-text"},
            "Use the up and down arrows to move between sentences. Scrolling pauses auto-scroll."),
          E("div",{role:"status",className:problem || !lines ? "ra-message" : ""},
            problem || (!lines && open ? "Loading transcript…" : "")),
          lines && lines.map((line,i) => E("button", {
              type:"button", className:"ra-line", key:line.start, tabIndex:i===focusIndex ? 0 : -1,
              "aria-current":i===active ? "true" : undefined,
              "aria-label":line.text + " Play from " + stamp(line.start),
              onKeyDown:e => browse(e,i), onClick:() => seek(i)
            },
            E("time", {"aria-hidden":true, "data-label":stamp(line.start)}),
            E("span", {"data-effect":line.text.startsWith("[") ? "" : undefined},line.text))),
          lines && video.visuals && E("p",{className:"ra-note"}, E("strong",null,"On screen. "), video.visuals),
          lines && E("p",{className:"ra-note"},"Automatically transcribed. Some words may be inaccurate.")))));
}

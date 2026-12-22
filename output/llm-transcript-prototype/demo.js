// For the preview only. Start paused at the definition, with both views visible.
if (!location.search.includes("closed")) {
  window.addEventListener("load", async () => {
    const player = document.querySelector(".read-along video");
    if (!player) return;
    if (player.readyState < 1) await new Promise(r => player.addEventListener("loadedmetadata", r, {once:true}));
    player.currentTime = 31.15;
    const details=document.querySelector(".ra-panel");
    if (!details.open) details.open = true;
    await document.fonts.ready;
    requestAnimationFrame(() => requestAnimationFrame(() => {
      const heading=document.querySelector(".lesson-title");
      const area=document.querySelector(".lesson-video-expanded");
      const top=innerWidth>600 && heading && area.getBoundingClientRect().bottom - heading.getBoundingClientRect().top < innerHeight-116 ? heading : area;
      window.scrollBy({top: top.getBoundingClientRect().top-(top===heading ? 92 : 82), behavior:"instant"});
    }));
  });
}

# What’s an LLM? · Approved animated version

Installed locally in `17c50cac` and queued for batch deployment. No push or public deployment during this release.

- Approved web export is `output/whats-an-llm-animated/Whats-an-LLM-final-outro-720p.mp4`. Its build and narration notes are in the adjacent README. The original 1080p master is retained there.
- The installed MP4 and built site copy match the approved export byte for byte. The English VTT matches the approved file with the trailing blank line removed. The player loads the same VTT for the transcript.
- SHA-256 of installed MP4 is `3e85891b80261bb83e020e6531fe2e67ded96e907d720b8efe1c6cbb294bc36c`.
- The `aihistory` entry uses cache key `20261221animated` and displays 2:26. Actual runtime is 145.8 seconds at 30 fps, 4,374 frames. The reading, board and packet use the revised definitions.
- The website build, site file checks, video-first layout tests, migration hash verification and `check_release.py` passed. Headless Chrome loaded the local built lesson, started playback, sought to the revised definition with captions, opened the transcript and played the ending through completion. All 59 cues loaded.
- The transition guard flagged ten of sixteen boundaries. Inspection of the frame sequences showed that each flag corresponds to a deliberate multicolor wipe in `scenes.h`. No stray shots were present. The final fade and silent three-second hold were verified.

"""Shared final pass for course videos. Times are measured in output frames."""
from pathlib import Path

CARD = Path(__file__).resolve().parent / 'assets' / 'course-outro.png'
FADE_SECONDS = 0.30
HOLD_SECONDS = 3


def plan(start_frame, fps=30):
    """The fade starts after the lesson's last spoken line and reading pause."""
    if start_frame < 1 or fps <= 0:
        raise ValueError('A course outro needs a preceding lesson and a positive frame rate')
    fade = round(FADE_SECONDS * fps)
    hold = round(HOLD_SECONDS * fps)
    return dict(asset=CARD.name, start_frame=start_frame, fade_frames=fade,
                hold_frames=hold, end_frame=start_frame + fade + hold)


def ffmpeg_args(start_frame, width, height, fps=30, *, captions=None):
    """Place after input 0 (picture) and input 1 (audio), with optional VTT captions.

    start_frame is the first frame of the transition. Only supply silence beyond
    that point. Use the lesson frame count to retain the whole lesson.
    """
    if width * 9 != height * 16:
        raise ValueError('Use a 16:9 canvas for the course end card')
    timing = plan(start_frame, fps)
    count = timing['end_frame']
    offset = start_frame / fps
    fade = timing['fade_frames'] / fps
    # Extend the final lesson frame for the dissolve. Set a finite duration on
    # both streams so a caption track ending earlier cannot cut the hold short.
    filters = (
        f'[0:v]setpts=PTS-STARTPTS,fps={fps},trim=end_frame={start_frame},'
        f'tpad=stop_mode=clone:stop={timing["fade_frames"]+1},format=gbrp[lesson];'
        f'[2:v]scale={width}:{height}:flags=lanczos,format=gbrp,setsar=1,'
        f'loop=loop={count}:size=1:start=0,setpts=N/({fps}*TB),fps={fps}[card];'
        f'[lesson][card]xfade=transition=fade:duration={fade}:offset={offset},'
        f'trim=end_frame={count},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];'
        f'[1:a]asetpts=PTS-STARTPTS,atrim=end={offset},apad,atrim=end={count/fps}[a]'
    )
    inputs = ['-framerate', str(fps), '-i', str(CARD)]
    streams = ['-map', '[v]', '-map', '[a]']
    if captions is not None:
        inputs += ['-i', str(captions)]
        streams += ['-map', '3:s:0', '-c:s', 'mov_text']
    return [*inputs, '-filter_complex', filters, *streams, '-colorspace', 'bt709',
            '-color_trc', 'bt709', '-color_primaries', 'bt709']

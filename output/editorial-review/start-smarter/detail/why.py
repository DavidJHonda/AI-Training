"""Restore the three animated cards in sync with the original spoken introduction."""
from base import S, av, np

def cards(poster, length):
    source = S/'checks/pre-release/why-learn-ai.mp4'
    still = poster.to_ndarray(format='yuv420p')
    with av.open(str(source)) as c:
        v = c.streams.video[0]
        c.seek(int(77.7/v.time_base), stream=v)
        stream = (f for f in c.decode(v) if f.time >= 77.999)
        for u in range(length):
            if u <= 164:
                frame = next(stream)
                assert abs(frame.time - (78 + u/30)) < .001
                raw = frame.to_ndarray(format='yuv420p')
            if u < 10:
                raw = (still*((10-u)/10) + raw*(u/10)).astype(np.uint8)
            yield av.VideoFrame.from_ndarray(raw, format='yuv420p')

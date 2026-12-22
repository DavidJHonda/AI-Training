"""Exercise the production and repair paths with disposable test media."""
from pathlib import Path
import subprocess
import json
import tempfile
import unittest

import cv2
import imageio_ffmpeg
import numpy as np

if __package__:
    from . import course_outro, editspec_build as edit, grade_bundle
else:
    import course_outro
    import editspec_build as edit
    import grade_bundle


class ReferenceTest(unittest.TestCase):
    def test_review_uses_current_registry_sources(self):
        root = Path(__file__).resolve().parents[2]
        kits = json.loads((root / "gemini-notebook/upload-sets.json").read_text())
        for row in kits["lessons"]:
            with self.subTest(slug=row["slug"]):
                source = grade_bundle.lesson_source(row["slug"] + "-v2")
                self.assertEqual(source, root / row["markdown"])
                self.assertTrue(source.is_file())

    def test_board_outline_at_delivery_sizes(self):
        self.assertEqual(edit.RING_PX, 4)
        self.assertEqual(edit.ken_burns_path.ring_px(1080), 6)


class VideoWorkflowTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = self.root / "input.mp4"
        vtt = self.root / "input.en.vtt"
        vtt.write_text("WEBVTT\n\n00:00:00.010 --> 00:00:00.450\nExample\n")
        self.ff = imageio_ffmpeg.get_ffmpeg_exe()
        subprocess.run([self.ff, "-v", "error", "-f", "lavfi", "-i",
                        "color=red:s=1280x720:r=30:d=0.5", "-f", "lavfi", "-i",
                        "sine=frequency=440:sample_rate=48000:duration=0.5",
                        "-i", str(vtt), "-c:s", "mov_text", "-c:a", "aac",
                        "-c:v", "libx264", "-preset", "ultrafast", str(self.source)], check=True)

    def build(self, name):
        b = edit.Build(self.root, self.source, self.root / name, self.root / (name + ".mp4"))
        b.loop = np.zeros(4800)
        b.audio = np.ones(15 * edit.SPF) * 300
        b.keep(0, 15, "Teaching point")
        return b

    def stream(self, path, kind):
        return subprocess.check_output([self.ff, "-v", "error", "-i", str(path),
                                        "-map", "0:" + kind, "-c", "copy", "-f", "hash", "-"])

    def test_production(self):
        b = self.build("fresh")
        b.pause(120, "Settled hold")
        b.finish_audio()
        b.manifest()
        m = b.render(clean_corner=False)
        self.assertEqual(m["outro"], course_outro.plan(45))
        self.assertEqual(m["total_frames"], 45 + 9 + 90)
        self.assertEqual(m["timeline"][-2]["end_frame"], 45)
        cap = cv2.VideoCapture(str(b.dest))
        target = cv2.resize(cv2.imread(str(course_outro.CARD)), (1280, 720))
        errors = []
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            errors.append(cv2.absdiff(frame, target).mean())
        cap.release()
        self.assertEqual(len(errors), m["total_frames"])
        self.assertGreater(min(errors[:45]), 25)
        self.assertTrue(np.all(np.diff(errors[45:55]) < 0))
        self.assertLess(max(errors[-90:]), 5)
        sound = subprocess.check_output([self.ff, "-v", "error", "-i", str(b.dest),
                                         "-map", "0:a", "-f", "s16le", "-"])
        samples = np.frombuffer(sound, np.int16)
        self.assertLess(abs(len(samples) - 144 * edit.SPF), 1024)
        self.assertTrue(np.any(samples[:15 * edit.SPF]))
        self.assertFalse(np.any(samples[45 * edit.SPF:]))

    def test_repairs_preserve_timeline(self):
        for mode in ("visual_repair", "edited_audio"):
            b = self.build(mode)
            b.finish_audio()
            b.manifest()
            m = b.render(mode=mode)
            self.assertNotIn("outro", m)
            self.assertEqual(m["total_frames"], 15)
            cap = cv2.VideoCapture(str(b.dest))
            self.assertEqual(cap.get(cv2.CAP_PROP_FRAME_COUNT), 15)
            cap.release()
            if mode == "visual_repair":
                for kind in ("a", "s"):
                    self.assertEqual(self.stream(b.dest, kind), self.stream(self.source, kind))
            else:
                self.assertNotEqual(self.stream(b.dest, "a"), self.stream(self.source, "a"))

    def test_second_pass_preserves_existing_outro(self):
        first = self.build("original")
        first.finish_audio()
        first.manifest()
        original = first.render(clean_corner=False)
        repair = edit.Build(self.root, first.dest, self.root / "repair", self.root / "repair.mp4")
        repair.loop = np.zeros(4800)
        count = original["total_frames"]
        repair.audio = np.zeros(count * edit.SPF)
        repair.keep(0, count, "Existing cut including outro")
        repair.finish_audio()
        repair.manifest()
        m = repair.render(mode="visual_repair")
        self.assertEqual(m["total_frames"], count)
        cap = cv2.VideoCapture(str(repair.dest))
        self.assertEqual(cap.get(cv2.CAP_PROP_FRAME_COUNT), count)
        cap.release()
        self.assertEqual(self.stream(first.dest, "a"), self.stream(repair.dest, "a"))

    def test_reject_retimed_visual_repair(self):
        b = self.build("retimed")
        b.pause(1, "Extra frame")
        b.finish_audio()
        with self.assertRaisesRegex(ValueError, "frame count"):
            b.render(mode="visual_repair")
        self.assertFalse(b.dest.exists())


if __name__ == "__main__":
    unittest.main()

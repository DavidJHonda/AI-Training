#!/usr/bin/env python3
"""Serve the static site locally using the same exact rewrites and static-path headers as vercel.json."""
import argparse
import json
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / 'vercel.json').read_text())
REWRITES = CONFIG['rewrites']
HEADERS = CONFIG.get('headers', [])


def rewrite_url(url):
    parts = urlsplit(url)
    query = parse_qs(parts.query, keep_blank_values=True)
    path = parts.path.rstrip('/') or '/'
    for rule in REWRITES:
        if path == rule['source'] and all(c['key'] in query for c in rule.get('has', [])):
            return urlunsplit(('', '', rule['destination'], parts.query, ''))
    return url


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        self.path = rewrite_url(self.path)
        # A seek to a caption cue can otherwise require downloading the whole movie.
        path = Path(self.translate_path(self.path))
        span = re.fullmatch(r'bytes=(\d+)-(\d*)', self.headers.get('Range', ''))
        if span and path.suffix == '.mp4' and path.is_file():
            return self.serve_video_range(path, span)
        super().do_GET()

    def serve_video_range(self, path, span):
        size = path.stat().st_size
        start = int(span[1])
        end = min(int(span[2] or size - 1), size - 1)
        if start > end:
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{size}')
            self.end_headers()
            return
        with path.open('rb') as source:
            source.seek(start)
            self.send_response(206)
            self.send_header('Content-Type', 'video/mp4')
            self.send_header('Accept-Ranges', 'bytes')
            self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
            self.send_header('Content-Length', str(end - start + 1))
            self.end_headers()
            while start <= end:
                chunk = source.read(min(65536, end - start + 1))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    # Browsers cancel outstanding ranges when switching lessons.
                    break
                start += len(chunk)

    def do_HEAD(self):
        self.path = rewrite_url(self.path)
        super().do_HEAD()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        for rule in HEADERS:
            if urlsplit(self.path).path == rule['source']:
                for header in rule['headers']:
                    self.send_header(header['key'], header['value'])
        super().end_headers()


class CourseServer(ThreadingHTTPServer):
    # Leave room for concurrent artwork, captions and media requests.
    request_queue_size = 128


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8878)
    parser.add_argument('--built', action='store_true', help='Serve only the output of node scripts/build-site.cjs')
    args = parser.parse_args()
    if args.built:
        ROOT = ROOT / CONFIG['outputDirectory']
        if not (ROOT / 'index.html').is_file():
            parser.error('Run node scripts/build-site.cjs first')
    CourseServer(('127.0.0.1', args.port), Handler).serve_forever()

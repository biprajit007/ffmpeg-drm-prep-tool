#!/usr/bin/env python3
"""Prepare packaging-friendly fragmented outputs and mock key rotation metadata."""
import argparse, json, shutil, subprocess, time
from pathlib import Path

def require(x):
    if shutil.which(x) is None: raise SystemExit(f'Missing required binary: {x}')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); p.add_argument('output_dir'); p.add_argument('--segment-seconds', type=int, default=6); p.add_argument('--dry-run', action='store_true')
    a=p.parse_args(); require('ffmpeg'); out=Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    manifest=out/'mock_keys.json'; manifest.write_text(json.dumps({'generated_at': int(time.time()), 'rotation_seconds': a.segment_seconds, 'keys':[{'kid':'demo-1','uri':'https://example.invalid/key/1'}]}, indent=2))
    cmd=['ffmpeg','-y','-i',a.input,'-movflags','frag_keyframe+empty_moov','-f','hls','-hls_time',str(a.segment_seconds),str(out/'index.m3u8')]
    print(' '.join(cmd))
    if not a.dry_run: subprocess.check_call(cmd)
if __name__ == '__main__': main()

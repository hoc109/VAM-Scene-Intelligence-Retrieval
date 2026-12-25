"""Tra mã và mốc cục bộ. Chỉ đọc bản kê do audit_samples tạo."""
import argparse
import json
from audit_samples import OUT, lookup, replay
from scene04 import load


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--cue", help="Nhãn nguồn hoặc từ xuất hiện trong caption")
    mode.add_argument("--code", help="B01…B05, C01…C05 hoặc W01…W05")
    ap.add_argument("--frame", type=int, help="frameIndex, chỉ số JSONL hoặc hậu tố Waymo")
    ap.add_argument("--camera", default="FRONT")
    options = ap.parse_args()
    manifest = load(OUT / "manifest.json")
    if options.cue:
        codes = lookup(manifest, options.cue)
        output = dict(candidates=codes, reason_code="ok" if codes else "no_metadata_match")
    else:
        result, status = replay(manifest, options.code, options.frame, options.camera.upper())
        output = dict(result=result, reason_code=status)
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

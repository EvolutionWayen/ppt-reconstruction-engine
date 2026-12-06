"""Pixel-level image regression metrics for rendered slide PNGs."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

def compare_images(reference_path, actual_path, diff_path=None, changed_threshold=12):
    ref=Image.open(reference_path).convert("RGB")
    act=Image.open(actual_path).convert("RGB")
    if ref.size!=act.size:
        return {"status":"fail","reason":"dimension_mismatch","reference_size":list(ref.size),
                "actual_size":list(act.size),"mae":None,"changed_pixel_ratio":1.0}
    diff=ImageChops.difference(ref,act)
    mae=sum(ImageStat.Stat(diff).mean)/3
    hist=diff.convert("L").point(lambda p:255 if p>changed_threshold else 0).histogram()
    changed=sum(hist[1:])/max(1,ref.width*ref.height)
    if diff_path:
        Path(diff_path).parent.mkdir(parents=True,exist_ok=True)
        diff.save(diff_path)
    return {"status":"compared","width_px":ref.width,"height_px":ref.height,
            "mae_rgb":round(mae,4),"changed_pixel_ratio":round(changed,6),
            "changed_pixel_threshold":changed_threshold,
            "diff_image":str(diff_path) if diff_path else None,
            "disclaimer":"Pixel metrics are sensitive to fonts, renderer versions, antialiasing and rasterization settings."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("reference",type=Path)
    p.add_argument("actual",type=Path)
    p.add_argument("--diff",type=Path)
    p.add_argument("--max-mae",type=float,default=2.0)
    p.add_argument("--max-changed-ratio",type=float,default=.01)
    args=p.parse_args()
    report=compare_images(args.reference,args.actual,args.diff)
    report["thresholds"]={"max_mae_rgb":args.max_mae,"max_changed_pixel_ratio":args.max_changed_ratio}
    report["regression_status"]="pass" if report.get("status")=="compared" and report["mae_rgb"]<=args.max_mae and report["changed_pixel_ratio"]<=args.max_changed_ratio else "fail"
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 0 if report["regression_status"]=="pass" else 1

if __name__=="__main__":
    raise SystemExit(main())

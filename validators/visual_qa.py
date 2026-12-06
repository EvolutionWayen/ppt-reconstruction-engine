"""Deterministic layout QA for normalized-canvas Design Object Model V2 documents.

This engine reports measurable geometry/layout defects. It deliberately does not claim
to score subjective beauty, brand fit, semantic hierarchy, or PowerPoint rendering fidelity.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from typing import Any

def _rect(obj):
    g=obj.get("geometry",{})
    if g.get("coordinate_space")!="normalized_canvas":
        return None
    b=g.get("bounds",{})
    vals=[b.get(k) for k in ("x","y","width","height")]
    if not all(isinstance(v,(int,float)) for v in vals):
        return None
    x,y,w,h=vals
    return (x,y,x+w,y+h)

def _area(r):
    return max(0,r[2]-r[0])*max(0,r[3]-r[1])

def _intersection(a,b):
    w=max(0,min(a[2],b[2])-max(a[0],b[0]))
    h=max(0,min(a[3],b[3])-max(a[1],b[1]))
    return w*h

def _contains(a,b,eps=1e-9):
    return a[0]<=b[0]+eps and a[1]<=b[1]+eps and a[2]>=b[2]-eps and a[3]>=b[3]-eps

def _intentional(a,b):
    for source,target in ((a,b),(b,a)):
        for rel in source.get("relationships",[]):
            if rel.get("target_id")==target.get("object_id") and rel.get("intentional") is True:
                return True
    return False

def _text_metrics(obj, slide_width_pt, slide_height_pt):
    payload=obj.get("payload",{})
    rect=_rect(obj)
    if rect is None:
        return None
    box_w=(rect[2]-rect[0])*slide_width_pt
    box_h=(rect[3]-rect[1])*slide_height_pt
    insets=payload.get("insets_pt",{})
    box_w-=insets.get("left_pt",0)+insets.get("right_pt",0)
    box_h-=insets.get("top_pt",0)+insets.get("bottom_pt",0)
    estimated_lines=0
    max_font=0
    has_explicit_font=False
    for paragraph in payload.get("paragraphs",[]):
        width_used=0
        lines=1
        for run in paragraph.get("runs",[]):
            size=run.get("font_size_pt",18)
            has_explicit_font=has_explicit_font or "font_size_pt" in run
            max_font=max(max_font,size)
            for ch in run.get("text",""):
                if ch=="\n":
                    lines+=1
                    width_used=0
                    continue
                factor=1.0 if ord(ch)>0x2E7F else (0.58 if ch in "MW@#%&" else 0.52)
                width_used += size*factor
                if width_used>box_w and box_w>0:
                    lines+=1
                    width_used=size*factor
        estimated_lines+=lines
    estimated_height=estimated_lines*max(max_font,18)*1.2
    return {"box_width_pt":round(box_w,2),"box_height_pt":round(box_h,2),
            "estimated_lines":estimated_lines,"estimated_text_height_pt":round(estimated_height,2),
            "max_font_size_pt":max_font,"font_size_explicit":has_explicit_font}

def analyze_document(document:dict[str,Any], overlap_threshold:float=0.08,
                     slide_width_pt:float=960, slide_height_pt:float=540)->dict[str,Any]:
    objects=document.get("objects",[]) if isinstance(document,dict) else []
    findings=[]
    visible=[]
    rects={}
    for obj in objects:
        if not isinstance(obj,dict) or obj.get("layer",{}).get("hidden",False):
            continue
        oid=obj.get("object_id","<missing-id>")
        rect=_rect(obj)
        if rect is None:
            findings.append({"rule_id":"GEO-001","severity":"info","object_ids":[oid],
                "message":"Geometry is not normalized_canvas; spatial QA skipped for this object."})
            continue
        rects[oid]=rect
        visible.append(obj)
        x1,y1,x2,y2=rect
        if x1<0 or y1<0 or x2>1 or y2>1:
            findings.append({"rule_id":"GEO-002","severity":"error","object_ids":[oid],
                "message":"Object bounds extend beyond the slide canvas."})
        if x2<=x1 or y2<=y1:
            findings.append({"rule_id":"GEO-003","severity":"error","object_ids":[oid],
                "message":"Object has non-positive visible bounds."})

    for i,a in enumerate(visible):
        ra=rects[a["object_id"]]
        for b in visible[i+1:]:
            rb=rects[b["object_id"]]
            if a.get("kind")=="line" or b.get("kind")=="line":
                continue
            inter=_intersection(ra,rb)
            if inter<=0 or _intentional(a,b):
                continue
            # A fully contained object is commonly a foreground element on a panel/background.
            if _contains(ra,rb) or _contains(rb,ra):
                continue
            denom=min(_area(ra),_area(rb))
            ratio=inter/denom if denom else 0
            if ratio>=overlap_threshold:
                findings.append({"rule_id":"LAY-001","severity":"warning" if ratio<0.25 else "error",
                    "object_ids":[a["object_id"],b["object_id"]],
                    "overlap_ratio":round(ratio,4),
                    "message":"Two objects intersect without an explicit intentional-overlap relationship."})

    text_reports=[]
    for obj in visible:
        if obj.get("kind")!="text":
            continue
        metrics=_text_metrics(obj,slide_width_pt,slide_height_pt)
        if metrics is None:
            continue
        text_reports.append({"object_id":obj.get("object_id"),**metrics})
        if metrics["estimated_text_height_pt"]>metrics["box_height_pt"]+1:
            findings.append({"rule_id":"TXT-001","severity":"warning",
                "object_ids":[obj.get("object_id")],
                "message":"Estimated text height exceeds text-box height; verify wrapping, font metrics and autofit.",
                "estimated_text_height_pt":metrics["estimated_text_height_pt"],
                "box_height_pt":metrics["box_height_pt"]})

    counts={s:sum(1 for f in findings if f["severity"]==s) for s in ("error","warning","info")}
    penalty=counts["error"]*12+counts["warning"]*4
    score=max(0,100-penalty)
    return {
        "report_version":"1.0.0","status":"fail" if counts["error"] else ("review" if counts["warning"] else "pass"),
        "scores":{"geometry_integrity":max(0,100-counts["error"]*20),
                  "layout_safety_heuristic":score,
                  "subjective_aesthetic_quality":"not_scored"},
        "summary":{"object_count":len(objects),"visible_object_count":len(visible),
                   "finding_count":len(findings),**counts},
        "text_metrics":text_reports,"findings":findings,
        "limitations":[
            "Overlap analysis uses axis-aligned normalized bounding boxes; it does not inspect actual glyph or alpha-mask pixels.",
            "Text overflow is an estimate and depends on font metrics, shaping, line spacing and renderer behavior.",
            "Contained overlaps are ignored as likely panel/background composition; reviewers must inspect exceptions.",
            "This report does not score subjective aesthetics, semantic hierarchy, brand compliance or image focal-point obstruction."
        ]
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("document",type=Path)
    p.add_argument("--output",type=Path)
    p.add_argument("--overlap-threshold",type=float,default=.08)
    args=p.parse_args()
    try:
        doc=json.loads(args.document.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
    report=analyze_document(doc,args.overlap_threshold)
    rendered=json.dumps(report,ensure_ascii=False,indent=2)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(rendered,encoding="utf-8")
    print(rendered,end="")
    return 1 if report["status"]=="fail" else 0

if __name__=="__main__":
    raise SystemExit(main())

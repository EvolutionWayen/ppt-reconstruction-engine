"""Explainable, deterministic AIE V1 metrics for Design Object Model V2 documents.

This module intentionally does not claim to measure subjective beauty.
"""
from __future__ import annotations
import argparse, json, math, sys
from pathlib import Path
from typing import Any

DEFAULTS = {"font_size_ratio_review": 4.5, "alignment_tolerance": 0.012,
            "margin_spread_review": 0.08, "object_count_review": 28,
            "occupied_area_review": 0.72, "distinct_color_review": 8}

def _rect(obj):
    g=obj.get("geometry",{})
    if g.get("coordinate_space")!="normalized_canvas": return None
    b=g.get("bounds",{})
    vals=[b.get(k) for k in ("x","y","width","height")]
    if not all(isinstance(v,(int,float)) for v in vals): return None
    x,y,w,h=vals
    return (x,y,x+w,y+h) if w>0 and h>0 else None

def _walk_colors(value):
    if isinstance(value,dict):
        for k,v in value.items():
            if k in ("color","foreground_color","background_color") and isinstance(v,str) and len(v) in (7,9) and v.startswith("#"):
                yield v.upper()[:7]
            elif k in ("r","g","b") and all(isinstance(value.get(c),int) for c in ("r","g","b")):
                yield "#{:02X}{:02X}{:02X}".format(value["r"],value["g"],value["b"])
                break
            else: yield from _walk_colors(v)
    elif isinstance(value,list):
        for item in value: yield from _walk_colors(item)

def _text_runs(obj):
    for p in obj.get("payload",{}).get("paragraphs",[]):
        for run in p.get("runs",[]): yield run

def analyze_document(document:dict[str,Any], profile:dict[str,Any]|None=None, brand:dict[str,Any]|None=None)->dict[str,Any]:
    thresholds={**DEFAULTS, **(profile or {}).get("thresholds",{})}
    objects=document.get("objects",[]) if isinstance(document,dict) else []
    visible=[o for o in objects if isinstance(o,dict) and not o.get("layer",{}).get("hidden",False)]
    findings=[]; evidence=[]
    def finding(rule, severity, message, object_ids=None, **metrics):
        findings.append({"rule_id":rule,"severity":severity,"message":message,
                         "object_ids":object_ids or [],"evidence":metrics})
    sizes=[]; missing_size=[]; missing_family=[]; families=set()
    for o in visible:
        if o.get("kind")!="text": continue
        for run in _text_runs(o):
            oid=o.get("object_id","<missing-id>")
            if isinstance(run.get("font_size_pt"),(int,float)) and run["font_size_pt"]>0: sizes.append((run["font_size_pt"],oid))
            else: missing_size.append(oid)
            if run.get("font_family"): families.add(run["font_family"])
            else: missing_family.append(oid)
    ratio=(max(x[0] for x in sizes)/min(x[0] for x in sizes)) if sizes else None
    if ratio is not None and ratio>thresholds["font_size_ratio_review"]:
        finding("AIE-TYP-001","review","Font-size scale spans an unusually wide range; verify deliberate hierarchy.",
                sorted({x[1] for x in sizes}),min_font_pt=min(x[0] for x in sizes),max_font_pt=max(x[0] for x in sizes),ratio=round(ratio,3))
    if missing_size or missing_family:
        finding("AIE-TYP-002","info","Typographic declarations are incomplete; renderer defaults may change appearance.",
                sorted(set(missing_size+missing_family)),runs_missing_size=len(missing_size),runs_missing_family=len(missing_family))
    rect_items=[(o,_rect(o)) for o in visible]
    rect_items=[(o,r) for o,r in rect_items if r]
    tolerance=thresholds["alignment_tolerance"]
    alignments={}
    for axis,idx in (("left",0),("top",1)):
        vals=[r[idx] for _,r in rect_items]
        clusters=[]
        for v in vals:
            if not any(abs(v-c)<=tolerance for c in clusters): clusters.append(v)
        alignments[axis]={"distinct_anchor_count":len(clusters),"object_count":len(vals),"tolerance":tolerance}
        if len(vals)>=3 and len(clusters)>max(2,math.ceil(len(vals)*0.7)):
            finding("AIE-LAY-001","info",f"Few objects share a common {axis} alignment anchor.",
                    [o.get("object_id") for o,_ in rect_items],axis=axis,distinct_anchor_count=len(clusters),object_count=len(vals))
    margins=[]
    for o,r in rect_items:
        x1,y1,x2,y2=r
        if x1<=.12: margins.append(("left",x1,o.get("object_id")))
        if y1<=.12: margins.append(("top",y1,o.get("object_id")))
        if x2>=.88: margins.append(("right",1-x2,o.get("object_id")))
        if y2>=.88: margins.append(("bottom",1-y2,o.get("object_id")))
    for edge in ("left","right","top","bottom"):
        vals=[m[1] for m in margins if m[0]==edge]
        if len(vals)>=3 and max(vals)-min(vals)>thresholds["margin_spread_review"]:
            finding("AIE-LAY-002","review",f"Outer {edge} margins vary substantially among edge-aligned objects.",
                    [m[2] for m in margins if m[0]==edge],edge=edge,spread=round(max(vals)-min(vals),4))
    occupied=sum((r[2]-r[0])*(r[3]-r[1]) for _,r in rect_items)
    density={"visible_object_count":len(visible),"normalized_bounds_object_count":len(rect_items),
             "summed_occupied_area_ratio":round(occupied,4)}
    if len(visible)>thresholds["object_count_review"] or occupied>thresholds["occupied_area_review"]:
        finding("AIE-DEN-001","review","Slide may be visually dense; inspect semantic importance, whitespace and grouping.",
                [o.get("object_id") for o in visible],**density)
    colors=sorted(set(c for o in visible for c in _walk_colors(o)))
    brand_tokens=((brand or {}).get("tokens",{}).get("colors",{}))
    brand_colors=sorted(set(str(v).upper()[:7] for v in brand_tokens.values()
                             if isinstance(v,str) and len(v) in (7,9) and v.startswith("#")))
    brand_typography=(brand or {}).get("tokens",{}).get("typography",{})
    approved_fonts=sorted(set(v.get("font_family") for v in brand_typography.values()
                              if isinstance(v,dict) and v.get("font_family")))
    unmatched_colors=sorted(set(colors)-set(brand_colors)) if brand else []
    unapproved_fonts=sorted(set(families)-set(approved_fonts)) if brand and approved_fonts else []
    if len(colors)>thresholds["distinct_color_review"]:
        finding("AIE-COL-001","info","Many distinct declared solid colors are present; verify palette discipline.",
                [o.get("object_id") for o in visible],distinct_color_count=len(colors),colors=colors)
    else:
        evidence.append({"metric":"distinct_declared_solid_colors","value":len(colors),"colors":colors})
    scores={
      "typography":{"status":"measured" if sizes else "insufficient_evidence","font_size_ratio":round(ratio,3) if ratio is not None else None,"explicit_font_family_count":len(families)},
      "layout_grammar":{"status":"measured" if rect_items else "insufficient_evidence","alignment_clusters":alignments},
      "information_density":{"status":"measured" if rect_items else "insufficient_evidence",**density},
      "color_system":{"status":"measured" if colors else "insufficient_evidence","distinct_declared_solid_color_count":len(colors)},
      "composition":{"status":"expert_review_required"},
      "asset_quality":{"status":"expert_review_required"},
      "brand_fidelity":({"status":"measured_with_partial_constraints","brand_id":brand.get("brand_id"),
          "declared_brand_color_count":len(brand_colors),"used_brand_color_count":len(set(colors)&set(brand_colors)),
          "unmatched_declared_colors":unmatched_colors,"approved_font_families":approved_fonts,
          "unapproved_font_families":unapproved_fonts} if brand else
          {"status":"brand_profile_and_expert_review_required"}),
      "overall_aesthetic_quality":"not_scored"
    }
    return {"report_version":"1.0.0","engine":"AIE","profile_id":(profile or {}).get("profile_id"),
      "status":"review" if any(f["severity"]=="review" for f in findings) else "measured",
      "scores":scores,"summary":{"object_count":len(objects),"visible_object_count":len(visible),"finding_count":len(findings)},
      "findings":findings,"evidence":evidence,"confidence":{"level":"medium","basis":"Deterministic metrics over declared object-model properties; no rendered-pixel or expert calibration."},
      "review_requirements":["Inspect rendered slide for optical balance, semantic hierarchy, image focal-point obstruction and brand expression.",
        "Do not interpret heuristic metrics as universal design laws or a composite aesthetic score."],
      "limitations":["No rendered screenshot is sampled in V1; image resolution, crop quality, alpha edges and focal-point obstruction are not measured.",
        "Summed occupied area double-counts overlaps and is not a true union-area measurement.",
        "Alignment clusters detect shared anchors, not intended grid systems or optical alignment.",
        "Color counts include declared solid colors only; gradients, theme resolution and image pixels are not sampled.",
        "Brand constraints are surfaced but not scored until a calibrated brand-profile contract exists."]}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("document",type=Path)
    p.add_argument("--profile",type=Path); p.add_argument("--brand",type=Path); p.add_argument("--output",type=Path); args=p.parse_args()
    try:
        doc=json.loads(args.document.read_text(encoding="utf-8"))
        profile=json.loads(args.profile.read_text(encoding="utf-8")) if args.profile else None
        brand=json.loads(args.brand.read_text(encoding="utf-8")) if args.brand else None
        report=analyze_document(doc,profile,brand)
    except (OSError,json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
    rendered=json.dumps(report,ensure_ascii=False,indent=2)+"\n"
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(rendered,encoding="utf-8")
    print(rendered,end=""); return 0
if __name__=="__main__": raise SystemExit(main())

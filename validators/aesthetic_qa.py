"""Explainable Aesthetic Intelligence Engine V1."""
from __future__ import annotations
import argparse,json,re,sys
from pathlib import Path

HEX=re.compile(r"^#?([0-9a-fA-F]{6})$")
def rgb(v):
    if isinstance(v,dict): v=v.get("hex") or v.get("value") or v.get("color")
    if not isinstance(v,str): return None
    m=HEX.fullmatch(v.strip())
    return tuple(int(m.group(1)[i:i+2],16)/255 for i in (0,2,4)) if m else None
def lum(c):
    a=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]
    return .2126*a[0]+.7152*a[1]+.0722*a[2]
def contrast_ratio(a,b):
    x,y=sorted((lum(a),lum(b)),reverse=True); return (x+.05)/(y+.05)
def rect(o):
    g=o.get("geometry",{})
    if g.get("coordinate_space")!="normalized_canvas": return None
    b=g.get("bounds",{}); v=[b.get(k) for k in ("x","y","width","height")]
    if not all(isinstance(x,(int,float)) for x in v): return None
    x,y,w,h=v
    return (x,y,x+w,y+h) if w>0 and h>0 else None
def contains(a,b): return a[0]<=b[0] and a[1]<=b[1] and a[2]>=b[2] and a[3]>=b[3]
def walk_colors(v):
    if isinstance(v,dict):
        for k,x in v.items():
            if k.lower() in {"color","hex","foreground","background"} and rgb(x):
                c=rgb(x); yield "#"+"".join(f"{round(z*255):02X}" for z in c)
            yield from walk_colors(x)
    elif isinstance(v,list):
        for x in v: yield from walk_colors(x)
def runs(o):
    for p in o.get("payload",{}).get("paragraphs",[]):
        yield from p.get("runs",[])
def analyze_aesthetics(doc,brand=None,profile=None):
    objects=doc.get("objects",[]) if isinstance(doc,dict) else []
    visible=[o for o in objects if isinstance(o,dict) and not o.get("layer",{}).get("hidden",False)]
    measured=[(o,rect(o)) for o in visible]; measured=[x for x in measured if x[1] is not None]
    findings=[]; metrics={}
    def add(rule,severity,ids,message,values,confidence="high"):
        findings.append({"rule_id":rule,"severity":severity,"object_ids":ids,"message":message,
                         "measured_values":values,"confidence":confidence,
                         "evidence":{"source":"design_object_model_v2"}})
    # Composition proxies: shared edge guides and margins.
    tol=float((profile or {}).get("thresholds",{}).get("alignment_tolerance",.012))
    edges=[]
    for o,r in measured:
        edges.extend([(r[0],"left",o["object_id"]),(r[1],"top",o["object_id"]),
                      (r[2],"right",o["object_id"]),(r[3],"bottom",o["object_id"])])
    clusters=[]
    for val,edge,oid in edges:
        c=next((c for c in clusters if abs(c["mean"]-val)<=tol),None)
        if c:
            c["values"].append(val); c["ids"].append(oid); c["edges"].append(edge)
            c["mean"]=sum(c["values"])/len(c["values"])
        else: clusters.append({"mean":val,"values":[val],"ids":[oid],"edges":[edge]})
    margins=[min(r[0],r[1],1-r[2],1-r[3]) for _,r in measured]
    metrics["composition"]={"alignment_tolerance":tol,
      "shared_guides":[{"coordinate":round(c["mean"],4),"object_ids":sorted(set(c["ids"])),"edges":sorted(set(c["edges"]))}
                       for c in clusters if len(set(c["ids"]))>=2],
      "minimum_margin":round(min(margins),4) if margins else None,
      "mean_margin":round(sum(margins)/len(margins),4) if margins else None}
    for o,r in measured:
        if r[0]<0 or r[1]<0 or r[2]>1 or r[3]>1:
            add("AIE-GEO-001","error",[o["object_id"]],"Object exceeds slide canvas.",{"bounds":list(r)})
    # Density is an area proxy, not perceived clutter.
    area=sum((r[2]-r[0])*(r[3]-r[1]) for _,r in measured)
    envelope=((max((r[2] for _,r in measured),default=0)-min((r[0] for _,r in measured),default=0))*
              (max((r[3] for _,r in measured),default=0)-min((r[1] for _,r in measured),default=0))) if measured else 0
    metrics["density"]={"visible_object_count":len(visible),"summed_bbox_area_ratio":round(area,4),
                        "content_envelope_ratio":round(envelope,4),
                        "interpretation":"Geometric proxy; not a measure of perceived clutter."}
    # Typography scale.
    text_objects=[o for o in visible if o.get("kind")=="text"]
    sizes=[]; families=set()
    for o in text_objects:
        for run in runs(o):
            if isinstance(run.get("font_size_pt"),(int,float)) and run["font_size_pt"]>0: sizes.append(float(run["font_size_pt"]))
            if run.get("font_family"): families.add(run["font_family"])
    distinct=sorted(set(round(s,2) for s in sizes))
    metrics["typography"]={"explicit_run_count":len(sizes),"font_size_levels_pt":distinct,
      "level_count":len(distinct),"min_size_pt":min(sizes) if sizes else None,
      "max_size_pt":max(sizes) if sizes else None,"size_range_ratio":round(max(sizes)/min(sizes),3) if sizes else None,
      "font_families":sorted(families)}
    max_levels=int((profile or {}).get("thresholds",{}).get("max_font_size_levels",5))
    if len(distinct)>max_levels:
        add("AIE-TYPE-001","warning",[o["object_id"] for o in text_objects],
            "Typography uses more distinct font-size levels than the profile threshold.",
            {"observed_levels":len(distinct),"threshold":max_levels})
    # Explicit palette extraction and brand-token comparison.
    palette=sorted(set(c for o in visible for c in list(walk_colors(o.get("payload",{})))+list(walk_colors(o.get("style",{})))))
    tokens=(brand or {}).get("tokens",{}).get("colors",{})
    brand_palette={k:("#"+"".join(f"{round(x*255):02X}" for x in rgb(v))) for k,v in tokens.items() if rgb(v)}
    metrics["color"]={"observed_hex_colors":palette,"observed_color_count":len(palette),"brand_tokens":brand_palette}
    if brand_palette:
        extra=[c for c in palette if c not in set(brand_palette.values())]
        metrics["color"]["not_exact_brand_tokens"]=extra
        if extra: add("AIE-COLOR-001","info",[],"Colors outside the exact brand-token set were observed; approved tints and semantic exceptions need review.",
                      {"observed":extra,"brand_tokens":sorted(set(brand_palette.values()))},"medium")
    # Contrast only when explicit foreground and containing solid background are known.
    checks=[]
    for t in text_objects:
        tr=rect(t)
        if tr is None: continue
        fg=next((rgb(c) for c in walk_colors(t.get("payload",{})) if rgb(c)),None)
        if fg is None: continue
        candidates=[]
        for bg,bounds in measured:
            if bg.get("kind")=="shape" and contains(bounds,tr):
                color=next((rgb(c) for c in walk_colors(bg.get("payload",{})) if rgb(c)),None)
                if color is not None: candidates.append((bg,color))
        if candidates:
            bg,color=min(candidates,key=lambda x:x[0].get("layer",{}).get("z_index",0))
            ratio=contrast_ratio(fg,color)
            checks.append({"text_object_id":t["object_id"],"background_object_id":bg["object_id"],"ratio":round(ratio,2)})
            if ratio<4.5: add("AIE-COLOR-002","warning",[t["object_id"],bg["object_id"]],
                "Text/background contrast is below the 4.5:1 normal-text reference threshold.",
                {"contrast_ratio":round(ratio,2),"reference_threshold":4.5})
    metrics["contrast"]={"checks":checks,"scope":"Explicit text color over a containing solid-fill shape only."}
    images=[o for o in visible if o.get("kind")=="image"]
    metrics["assets"]={"image_count":len(images),"images_with_crop_metadata":sum("crop" in o.get("payload",{}) for o in images),
                       "pixel_resolution":"not_assessed"}
    subjective={k:{"status":"expert_review_required","score":None,"confidence":None,"evidence_refs":[]} for k in
      ("composition_balance","visual_hierarchy","reading_path","whitespace_quality","brand_aesthetic_fit","image_subject_protection","overall_art_direction")}
    return {"report_version":"1.0.0","engine":"AIE","engine_version":"1.0.0",
      "status":"review" if findings else "measured",
      "score_policy":"No aggregate aesthetic score in V1; measurements and subjective judgments remain separate.",
      "summary":{"object_count":len(objects),"visible_object_count":len(visible),"finding_count":len(findings),
                 "error_count":sum(f["severity"]=="error" for f in findings),"warning_count":sum(f["severity"]=="warning" for f in findings)},
      "dimension_status":{"composition":"measured_metrics_only","information_design":"not_scored","typography":"measured_metrics_only",
        "color":"measured_metrics_only","layout_grammar":"measured_metrics_only","asset_quality":"partial_inventory_only",
        "brand_fidelity":"exact_token_comparison_only"},
      "metrics":metrics,"findings":findings,"subjective_review":subjective,
      "provenance":{"document_model_version":doc.get("model_version"),"brand_profile_id":(brand or {}).get("brand_id"),
                    "design_profile_id":(profile or {}).get("profile_id"),"rule_lifecycle":"proposed"},
      "limitations":["Bounding boxes are not visible alpha/glyph pixels.","Exact palette matching does not understand approved tints or semantic roles.",
        "Contrast is not assessed over photos, gradients, transparency or complex overlays.","Density is a geometric proxy, not a clutter detector.",
        "Composition balance, hierarchy, reading path and art direction require calibrated expert or vision-model review."]}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("document",type=Path)
    p.add_argument("--brand",type=Path); p.add_argument("--profile",type=Path); p.add_argument("--output",type=Path)
    a=p.parse_args()
    try:
        d=json.loads(a.document.read_text(encoding="utf-8"))
        b=json.loads(a.brand.read_text(encoding="utf-8")) if a.brand else None
        prof=json.loads(a.profile.read_text(encoding="utf-8")) if a.profile else None
    except (OSError,json.JSONDecodeError) as e: print(f"ERROR: {e}",file=sys.stderr); return 2
    report=analyze_aesthetics(d,b,prof); out=json.dumps(report,ensure_ascii=False,indent=2)+"\n"
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(out,encoding="utf-8")
    print(out,end=""); return 1 if report["summary"]["error_count"] else 0
if __name__=="__main__": raise SystemExit(main())

"""LibreOffice headless rendering adapter; output is renderer-specific evidence."""
from __future__ import annotations
import argparse, json, shutil, subprocess, tempfile, re
from pathlib import Path

class RenderError(RuntimeError):
    pass

def render_pptx(pptx_path, output_dir, dpi=144):
    source = Path(pptx_path).resolve()
    target = Path(output_dir).resolve()
    if not source.is_file():
        raise FileNotFoundError(source)
    if dpi < 36 or dpi > 600:
        raise ValueError("dpi must be between 36 and 600")
    office = shutil.which("libreoffice") or shutil.which("soffice")
    pdfimages = shutil.which("pdftoppm")
    if not office or not pdfimages:
        raise RenderError("LibreOffice and poppler-utils (pdftoppm) are required")
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pptx-render-") as tmp:
        temp = Path(tmp)
        profile = (temp / "lo-profile").as_uri()
        cmd = [office, "--headless", f"-env:UserInstallation={profile}",
               "--convert-to", "pdf", "--outdir", str(temp), str(source)]
        converted = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        pdf = temp / f"{source.stem}.pdf"
        if converted.returncode != 0 or not pdf.is_file():
            raise RenderError(f"LibreOffice conversion failed: {converted.stderr[-2000:]}")
        prefix = target / f"{source.stem}-slide"
        raster = subprocess.run([pdfimages, "-png", "-r", str(dpi), str(pdf), str(prefix)],
                                capture_output=True, text=True, timeout=120)
        if raster.returncode != 0:
            raise RenderError(f"PDF rasterization failed: {raster.stderr[-2000:]}")
        pages = sorted(target.glob(f"{source.stem}-slide-*.png"),
                        key=lambda p: int(re.search(r"-(\d+)\.png$", p.name).group(1)))
        if not pages:
            raise RenderError("Renderer produced no slide PNG files")
        version = subprocess.run([office, "--version"], capture_output=True, text=True,
                                 timeout=20).stdout.strip()
        pdf_target = target / f"{source.stem}.pdf"
        shutil.copy2(pdf, pdf_target)
    from PIL import Image
    page_info = []
    for page in pages:
        with Image.open(page) as im:
            im.verify()
        with Image.open(page) as im:
            page_info.append({"file": page.name, "width_px": im.width, "height_px": im.height})
    return {"status": "rendered", "renderer": "LibreOffice", "renderer_version": version,
            "dpi": dpi, "pdf": str(pdf_target), "pages": page_info,
            "disclaimer": "LibreOffice output is renderer-specific; it is not proof of identical Microsoft PowerPoint rendering."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--dpi", type=int, default=144)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = render_pptx(args.pptx, args.output_dir, args.dpi)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")

if __name__ == "__main__":
    main()

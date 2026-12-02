"""Generate a crisp 250x250 black-and-white QR PNG matching D:\\Tailieu\\QRcode\\*.png."""

import os
import subprocess
import sys
from pathlib import Path

VENV_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "vnpmath-qr-venv"


def ensure_segno():
    try:
        import segno  # noqa: F401
        return
    except ImportError:
        pass

    venv_py = VENV_DIR / "Scripts" / "python.exe"
    if not venv_py.exists():
        subprocess.check_call([sys.executable, "-m", "venv", str(VENV_DIR)])
        subprocess.check_call(
            [str(venv_py), "-m", "pip", "install", "--quiet", "segno", "pillow"]
        )

    # Re-exec inside the isolated venv so global Python stays untouched
    if Path(sys.executable).resolve() != venv_py.resolve():
        raise SystemExit(subprocess.call([str(venv_py), *sys.argv]))


def make_qr(url: str, output_path: Path, size: int = 250) -> None:
    import io
    import segno
    from PIL import Image

    qr = segno.make(url, error="L")
    buf = io.BytesIO()
    qr.save(buf, kind="png", scale=8, border=0)
    buf.seek(0)
    img = Image.open(buf).convert("1").resize((size, size), Image.Resampling.NEAREST)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path, format="PNG", optimize=True)


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python make_qr.py <url> <output.png> [size=250]", file=sys.stderr)
        raise SystemExit(2)

    ensure_segno()
    url = sys.argv[1]
    out = Path(sys.argv[2])
    size = int(sys.argv[3]) if len(sys.argv) > 3 else 250
    make_qr(url, out, size)
    print(f"Created QR: {out} ({size}x{size}) -> {url}")


if __name__ == "__main__":
    main()

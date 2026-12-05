import os
import sys
from pathlib import Path

def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gen_image

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    
    target = out_dir / "entry.png"
    size = gen_image.generate_image_file(str(target))
    os.chmod(target, 0o644)
    print(f"Generated {target} successfully ({size} bytes).")

if __name__ == '__main__':
    main()

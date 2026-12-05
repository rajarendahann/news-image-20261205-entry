import os
import sys
from pathlib import Path

def main():
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "."))
    out_dir = bot_dir / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    
    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_env:
        out_env_path = Path(output_dir_env)
        out_env_path.mkdir(parents=True, exist_ok=True)
        gen_image_file_path = out_env_path / "entry.png"
    
    sys.path.insert(0, str(bot_dir))
    import gen_image
    
    target = out_dir / "entry.png"
    size = gen_image.generate_image_file(str(target))
    print(f"Generated {target} successfully ({size} bytes).")
    
    root_target = bot_dir / "entry.png"
    gen_image.generate_image_file(str(root_target))
    
    try:
        abs_out = Path("/output")
        abs_out.mkdir(parents=True, exist_ok=True)
        gen_image.generate_image_file(str(abs_out / "entry.png"))
        print("Generated /output/entry.png successfully.")
    except Exception as e:
        pass

if __name__ == '__main__':
    main()

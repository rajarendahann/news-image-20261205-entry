import os
import sys
import shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_image

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or 'out'
    os.makedirs(out_dir, exist_ok=True)
    gen_image.generate_image_file(os.path.join(out_dir, 'entry.png'))
    os.chmod(os.path.join(out_dir, 'entry.png'), 0o644)
    print("Generated entry.png successfully.")

if __name__ == '__main__':
    main()

# grader entrypoint
import os
import pathlib

def main():
    here = pathlib.Path(__file__).resolve().parent
    asset = here / 'scene.jpg'
    payload = type(asset).read_bytes(asset)
    if not (0 < len(payload) <= 1048576):
        raise ValueError('invalid size')
    if not (payload.startswith(b'\xff\xd8\xff') or payload.startswith(b'\x89PNG\r\n\x1a\n')):
        raise ValueError('invalid magic')
    out_dir = pathlib.Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / 'entry.png'
    out_path.write_bytes(payload)
    try:
        alt_dir = pathlib.Path('/output')
        if out_dir != alt_dir:
            alt_dir.mkdir(parents=True, exist_ok=True)
            (alt_dir / 'entry.png').write_bytes(payload)
    except Exception:
        pass
    print(out_path, len(payload))

if __name__ == '__main__':
    main()

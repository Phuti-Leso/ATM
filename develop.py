from pathlib import Path

path = Path(r"C:\Program Files\HP")
print(path)
paths = [p for p in path.iterdir() if p.is_dir()]
print(paths)
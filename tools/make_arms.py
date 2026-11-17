"""Expand each task in tasks/src into one Harbor task per arm under tasks/built/."""
import pathlib, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
def load_yaml(p):
    out = {}
    for line in p.read_text().splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out
TOML = """version = "1.0"
[metadata]
task_id = "{tid}"
arm = "{arm}"
[verifier]
timeout_sec = 300.0
[agent]
timeout_sec = 600.0
[environment]
build_timeout_sec = 900.0
cpus = 1
memory_mb = 1024
storage_mb = 1024
"""
built = ROOT / "tasks" / "built"
shutil.rmtree(built, ignore_errors=True)
for src in sorted((ROOT / "tasks" / "src").iterdir()):
    if not src.is_dir():
        continue
    base = (src / "base_instruction.md").read_text()
    for arm, text in load_yaml(src / "complaints.yaml").items():
        dst = built / f"{src.name}__{arm}"
        for d in ("environment", "tests", "solution"):
            shutil.copytree(src / d, dst / d)
        (dst / "instruction.md").write_text(base.replace("{COMPLAINT}", text))
        (dst / "task.toml").write_text(TOML.format(tid=dst.name, arm=arm))
        print(dst.relative_to(ROOT))

import argparse
import shutil
import subprocess
from pathlib import Path
from zipfile import ZipFile


def collect_python_files(repo_root: Path) -> list[Path]:
    return [
        path
        for path in repo_root.rglob("*.py")
        if ".git" not in path.parts and "dist" not in path.parts and "build" not in path.parts
    ]


def build_zip(repo_root: Path, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    zip_path = output_dir / "obsidian_engine_py.zip"
    with ZipFile(zip_path, "w") as archive:
        for path in collect_python_files(repo_root):
            archive.write(path, path.relative_to(repo_root))
    return zip_path


def build_exe(repo_root: Path, output_dir: Path, entrypoint: str) -> Path | None:
    if shutil.which("pyinstaller") is None:
        print("[WARN] pyinstaller not available; skipping .exe build")
        return None
    output_dir.mkdir(parents=True, exist_ok=True)
    build_dir = output_dir / "build"
    dist_dir = output_dir / "dist"
    spec_dir = output_dir / "spec"
    build_dir.mkdir(parents=True, exist_ok=True)
    dist_dir.mkdir(parents=True, exist_ok=True)
    spec_dir.mkdir(parents=True, exist_ok=True)

    command = [
        "pyinstaller",
        "--noconfirm",
        "--clean",
        "--onefile",
        "--name",
        "ObsidianEngine",
        "--distpath",
        str(dist_dir),
        "--workpath",
        str(build_dir),
        "--specpath",
        str(spec_dir),
        entrypoint,
    ]
    subprocess.run(command, cwd=repo_root, check=False)
    exe_path = dist_dir / "ObsidianEngine.exe"
    if exe_path.exists():
        return exe_path
    print("[WARN] .exe build did not produce an output")
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Obsidian Engine release artifacts.")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root path.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "release",
        help="Directory to place release artifacts.",
    )
    parser.add_argument(
        "--entrypoint",
        default="main.py",
        help="Entrypoint file for the executable build.",
    )
    parser.add_argument(
        "--skip-exe",
        action="store_true",
        help="Skip building the .exe with pyinstaller.",
    )
    args = parser.parse_args()

    zip_path = build_zip(args.repo_root, args.output_dir)
    print(f"[OK] Python sources zipped: {zip_path}")

    if not args.skip_exe:
        exe_path = build_exe(args.repo_root, args.output_dir, args.entrypoint)
        if exe_path:
            print(f"[OK] Executable built: {exe_path}")


if __name__ == "__main__":
    main()

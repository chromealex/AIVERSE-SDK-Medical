"""Prepare an isolated source tree without modifying the AIVERSE checkout."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

SDK = Path(__file__).resolve().parent


def prepare(engine, out):
    revision = json.loads((SDK / 'engine.lock.json').read_text())['revision']
    git = ['git', '-C', str(engine.resolve())]
    subprocess.run([*git, 'cat-file', '-e', revision + '^{commit}'], check=True)
    out = out.resolve()
    if out.exists():
        raise FileExistsError(f'Choose a new source directory: {out}')
    if any(p in out.parents for p in (SDK, engine.resolve())):
        raise ValueError('Keep staging outside both repositories')
    out.mkdir(parents=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / 'index'))
        subprocess.run([*git, 'read-tree', revision], env=env, check=True)
        subprocess.run([*git, '-c', 'core.autocrlf=false', 'checkout-index', '--all',
                        '--prefix=' + str(out) + os.sep], env=env, check=True)
    # Replace the two SDK-owned directories so deleted files cannot reappear.
    for rel in ('apps/studio-web/src/medical-sdk', 'tools/medical-sdk'):
        folder = out / rel
        for file in folder.iterdir():
            if file.name != 'manager.py' and file.is_file():
                file.unlink()
    for name in ('apps', 'tools', 'tests'):
        shutil.copytree(SDK / name, out / name, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'node_modules', '.DS_Store'))
    cmake = out / 'CMakeLists.txt'
    text = cmake.read_text()
    start = text.index('if(AIVERSE_BUILD_MEDICAL_SDK AND TARGET aiverse_editor_core)')
    end = text.index('\nif(AIVERSE_BUILD_TESTS AND TARGET aiverse_editor_core)', start)
    cmake.write_text(text[:start] + (SDK / 'cmake/MedicalSDK.cmake').read_text() + text[end:])
    print(f'Prepared {out} with engine {revision}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('engine', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    prepare(args.engine, args.output)

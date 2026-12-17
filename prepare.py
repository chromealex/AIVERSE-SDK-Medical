"""Prepare an isolated source tree without modifying the AIVERSE checkout."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

SDK = Path(__file__).resolve().parent


def human_creator_sources(repository):
    """Read the exact panel dependencies without switching either source checkout."""
    lock = json.loads((SDK / 'human-creator.lock.json').read_text())
    if not repository.is_dir():
        raise FileNotFoundError('Provide the Human Creator checkout with --human-creator')
    archive = subprocess.check_output([
        'git', '-C', str(repository), 'archive', '--format=zip', lock['revision'], *lock['files']])
    sources = {}
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        for name, digest in lock['files'].items():
            data = bundle.read(name)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError(f'Human Creator integrity check failed for {name}')
            sources[name] = data
    return sources


def install_human_creator(out, sources):
    for name, data in sources.items():
        dest = (out / 'tools/medical-sdk/HUMAN-CREATOR-LICENSE' if name == 'LICENSE'
                else out / 'apps/studio-web/src/panels' / Path(name).name)
        if dest.exists() and dest.read_bytes() != data:
            raise ValueError(f'Engine already supplies a different {dest.name}')
        dest.write_bytes(data)


def prepare(engine, out, human_creator=None):
    revision = json.loads((SDK / 'engine.lock.json').read_text())['revision']
    git = ['git', '-C', str(engine.resolve())]
    subprocess.run([*git, 'cat-file', '-e', revision + '^{commit}'], check=True)
    out = out.resolve()
    if out.exists():
        raise FileExistsError('Choose a new source directory')
    if any(p in out.parents for p in (SDK, engine.resolve())):
        raise ValueError('Keep staging outside both repositories')
    human_creator = (human_creator or SDK.parent / 'AIVERSE-SDK-HumanCreator').resolve()
    if human_creator == out or human_creator in out.parents:
        raise ValueError('Keep staging outside the Human Creator checkout')
    sources = human_creator_sources(human_creator)
    out.mkdir(parents=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / 'index'))
        subprocess.run([*git, 'read-tree', revision], env=env, check=True)
        subprocess.run([*git, '-c', 'core.autocrlf=false', 'checkout-index', '--all',
                        '--prefix=' + str(out) + os.sep], env=env, check=True)
    # Replace the two SDK-owned directories so deleted files cannot reappear.
    for rel in ('apps/studio-web/src/medical-sdk', 'tools/medical-sdk'):
        folder = out / rel
        if not folder.exists():
            continue
        for file in folder.iterdir():
            if file.name != 'manager.py' and file.is_file():
                file.unlink()
    for name in ('apps', 'tools', 'tests'):
        shutil.copytree(SDK / name, out / name, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'node_modules', '.DS_Store'))
    install_human_creator(out, sources)
    cmake = out / 'CMakeLists.txt'
    text = cmake.read_text()
    start = text.index('if(AIVERSE_BUILD_MEDICAL_SDK AND TARGET aiverse_editor_core)')
    end = text.index('\nif(AIVERSE_BUILD_TESTS AND TARGET aiverse_editor_core)', start)
    cmake.write_text(text[:start] + (SDK / 'cmake/MedicalSDK.cmake').read_text() + text[end:])
    print(f'Prepared Medical SDK with engine {revision}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('engine', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--human-creator', type=Path, help='Human Creator Git clone with the locked revision')
    args = parser.parse_args()
    prepare(args.engine, args.output, args.human_creator)

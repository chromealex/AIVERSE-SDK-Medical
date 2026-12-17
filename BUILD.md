# Build with AIVERSE

This repository owns the module, Studio panel, packaging, anatomical assets and SDK tests. The engine owns Studio, the loader, plugin manager, ECS, rendering and shared APIs. [Ownership rules](AGENTS.md). Local builds identify themselves as 1.5.4. Download links and the release catalog still point to the published package. The [engine lock](engine.lock.json) pins a public 5.0 development revision. The SDK now uses the shared Modeling library headers, and CMake detects whether the host expects a virtual navigation source or a C++20 concept. The hospital and facility adapters use the shared headers under `engine/toolkit` when available and fall back to `engine/systems` on the locked revision. The plugin ABI remains `aiverse-medical-1`. Existing projects need no data conversion for this SDK change.

The character viewport and appearance helpers now live in [Human Creator](https://github.com/chromealex/AIVERSE-SDK-HumanCreator). Preparation exports the engine to an empty staging directory, overlays this SDK and injects its CMake targets. It reads four UI sources and the MIT license directly from the [locked Human Creator commit](human-creator.lock.json), verifies their SHA-256 digests and includes the license in the package. Human Creator is a build dependency. Users of the packaged Medical SDK need no separate Human Creator installation.

Run from the repository root with Python 3.12, CMake, Xcode command line tools, Node 22 and Homebrew LZ4. Use Git clones containing both locked commits. The example assumes sibling AIVERSE and Human Creator checkouts. Override ENGINE, HUMAN_CREATOR and OUT to select other locations. Use a fresh build directory after changing engine revisions.

```sh
export ENGINE="${ENGINE:-$PWD/../AIVERSE}"
export HUMAN_CREATOR="${HUMAN_CREATOR:-$PWD/../AIVERSE-SDK-HumanCreator}"
export OUT="${OUT:-$PWD/../medical-standalone}"
mkdir -p "$OUT/tmp"
export TMPDIR="$OUT/tmp/" npm_config_cache="$OUT/npm" CLANG_MODULE_CACHE_PATH="$OUT/modules"
python3 prepare.py "$ENGINE" "$OUT/src" --human-creator "$HUMAN_CREATOR"
(cd "$OUT/src/apps/studio-web" && npm install && npm run build:medical && npm run test:human)
MAP="-ffile-prefix-map=$(cd "$OUT/src" && pwd -P)=. -ffile-prefix-map=$(cd "$OUT" && pwd -P)/build=build -ffile-prefix-map=$HOME=home"
cmake -S "$OUT/src" -B "$OUT/build" -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_FLAGS="$MAP" -DCMAKE_CXX_FLAGS="$MAP" -DCMAKE_OBJCXX_FLAGS="$MAP" -DAIVERSE_BUILD_MEDICAL_SDK=ON -DAIVERSE_BUILD_TESTS=ON
cmake --build "$OUT/build" --target medical_sdk_package aiverse_hospital_test --parallel 6
ctest --test-dir "$OUT/build" -R '^medical_hospital$' --no-tests=error --output-on-failure
python3 -B tests/package_privacy.py
python3 -B tests/medical_package.py "$OUT/build/MedicalSDK.zip"
```

The smoke test loads the native module. Run it with an arm64 Python process on a trusted local arm64 build. It uses a temporary plugin directory and synthetic inputs.

The build produces MedicalSDK.zip. The packager checks each uncompressed member for local build paths. Sign the module before creating release assets. A fresh build can differ. Keep [BodyParts3D attribution](tools/modeling/assets/NOTICE.md), [LZ4 terms](tools/medical-sdk/LZ4-LICENSE) and bundled third-party notices with redistributions. Source code is MIT licensed.

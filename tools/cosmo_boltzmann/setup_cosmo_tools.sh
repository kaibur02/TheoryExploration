#!/usr/bin/env bash
# Rebuild the pinned Track E likelihood data, patched CLASS and upstream control.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLS_DIR="${COSMO_TOOLS_DIR:-/tmp/cosmo_tools}"
mkdir -p "$TOOLS_DIR"
TOOLS_DIR="$(cd "$TOOLS_DIR" && pwd)"
export COSMO_TOOLS_DIR="$TOOLS_DIR"

clone_pinned() {
  local name="$1" url="$2" sha="$3" dest="$TOOLS_DIR/$1"
  if [ ! -d "$dest/.git" ]; then
    git clone --no-checkout "$url" "$dest"
  fi
  if ! git -C "$dest" cat-file -e "$sha^{commit}" 2>/dev/null; then
    git -C "$dest" fetch origin "$sha"
  fi
  if [[ $(git -C "$dest" rev-parse HEAD) != "$sha" ]] ||
     [[ -z $(git -C "$dest" ls-files) ]]; then
    git -C "$dest" checkout --detach "$sha"
  fi
  printf '%s at %s\n' "$name" "$sha"
}

verify_file() {
  printf '%s  %s\n' "$1" "$2" | sha256sum --check --status
}

download_pinned() {
  local url="$1" sha="$2" dest="$3" temp
  if verify_file "$sha" "$dest" 2>/dev/null; then return; fi
  temp="$(mktemp "${dest}.XXXXXXXX")"
  if curl -fLsS --connect-timeout 15 --max-time 120 "$url" -o "$temp" &&
     verify_file "$sha" "$temp"; then
    mv -- "$temp" "$dest"
  else
    rm -- "$temp"
    printf 'Download or checksum failed for %s\n' "$url" >&2
    return 1
  fi
}

class_url="https://github.com/lesgourg/class_public.git"
class_sha="9c8c7f6fa9db61d82859cd381b62ecfd360eb554"
clone_pinned "class_public_p4e1" "$class_url" "$class_sha"
clone_pinned "class_public_p4e1_vanilla" "$class_url" "$class_sha"
clone_pinned "planck-lite-py"     "https://github.com/heatherprince/planck-lite-py.git"     "2c0d0f67e59ce781654cf62dd7fb10757b0e60be"
clone_pinned "planck_PR4_lensing" "https://github.com/carronj/planck_PR4_lensing.git"      "e08f1dc256f0c442662a708eb22e2cb488408fee"
clone_pinned "act_dr6_lenslike"   "https://github.com/ACTCollaboration/act_dr6_lenslike.git" "5d54308ec60acbf545fd4e46a10091cc6f8a2237"
clone_pinned "DES-SN5YR"         "https://github.com/des-science/DES-SN5YR.git"            "c9a4fcafc4cbd19bd750dee47fc76194a45c181f"

patch="$SCRIPT_DIR/class_unimodular_diffusion.patch"
class_dir="$TOOLS_DIR/class_public_p4e1"
vanilla_dir="$TOOLS_DIR/class_public_p4e1_vanilla"
if ! git -C "$vanilla_dir" diff --quiet HEAD; then
  printf 'Expected a pristine tracked CLASS tree at %s\n' "$vanilla_dir" >&2
  exit 1
fi
if git -C "$class_dir" diff --quiet HEAD; then
  git -C "$class_dir" apply "$patch"
elif ! git -C "$class_dir" apply --reverse --check "$patch"; then
  printf 'Cannot verify the CLASS patch in %s. Use a fresh COSMO_TOOLS_DIR.\n' "$class_dir" >&2
  exit 1
else
  # Reverse-check also succeeds if unrelated changes are present.
  expected_index="$(mktemp "$TOOLS_DIR/class-index.XXXXXXXX")"
  rm -- "$expected_index"
  trap 'rm -f -- "$expected_index"' EXIT
  GIT_INDEX_FILE="$expected_index" git -C "$class_dir" read-tree HEAD
  GIT_INDEX_FILE="$expected_index" git -C "$class_dir" apply --cached "$patch"
  if ! GIT_INDEX_FILE="$expected_index" git -C "$class_dir" update-index --refresh >/dev/null ||
     ! GIT_INDEX_FILE="$expected_index" git -C "$class_dir" diff-files --quiet; then
    printf 'Unexpected changes alongside the CLASS patch in %s\n' "$class_dir" >&2
    exit 1
  fi
fi

bao_release="https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2"
bao_dir="$TOOLS_DIR/desi_bao_dr2"
bao_stem="desi_gaussian_bao_ALL_GCcomb"
mkdir -p "$bao_dir"
download_pinned "$bao_release/${bao_stem}_mean.txt" \
  "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585" "$bao_dir/${bao_stem}_mean.txt"
download_pinned "$bao_release/${bao_stem}_cov.txt" \
  "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509" "$bao_dir/${bao_stem}_cov.txt"

lowe_dir="$TOOLS_DIR/data/planck_2018_lowE_native"
lowe_zip="$TOOLS_DIR/planck_2018_lowE.zip"
lowe_hash="7efa150e762313f7920b7ae2b4f3cf3c7d3fdaaa6b1ae257b60b2c75279fe7b3"
mkdir -p "$lowe_dir"
if ! verify_file "$lowe_hash" "$lowe_dir/prob_table.txt" 2>/dev/null; then
  download_pinned "https://github.com/CobayaSampler/planck_native_data/releases/download/v1/planck_2018_lowE.zip" \
    "7537a97805952b862198b4319bf2dbc286200b945631f96583f254fd42a4183c" "$lowe_zip"
  lowe_tmp="$(mktemp "$lowe_dir/prob_table.XXXXXXXX")"
  if unzip -p "$lowe_zip" prob_table.txt >"$lowe_tmp" && verify_file "$lowe_hash" "$lowe_tmp"; then
    mv -- "$lowe_tmp" "$lowe_dir/prob_table.txt"
  else
    rm -- "$lowe_tmp"
    printf 'Unable to extract the verified SimAll table\n' >&2
    exit 1
  fi
fi
printf 'v1\n' > "$lowe_dir/version.dat"

if [ ! -x "$TOOLS_DIR/venv/bin/python" ]; then
  uv venv "$TOOLS_DIR/venv"
fi
python="$TOOLS_DIR/venv/bin/python"
uv pip install --python "$python" \
  numpy scipy sympy cython setuptools camb 'cobaya==3.6.2' 'py-bobyqa==1.5.0' getdist matplotlib pandas \
  "$TOOLS_DIR/planck_PR4_lensing"

capped=(systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 nice -n 10 ionice -c3)
for source in "$class_dir" "$vanilla_dir"; do
  "${capped[@]}" make -C "$source" -j4 libclass.a
  (cd "$source/python" && "${capped[@]}" "$python" setup.py build_ext --inplace)
done
TRACK_E_CLASS_DIR="$class_dir" "${capped[@]}" "$python" -B "$SCRIPT_DIR/check_physics.py"
printf 'Toolchain ready in %s\n' "$TOOLS_DIR"

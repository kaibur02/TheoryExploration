#!/usr/bin/env bash
# Reproducible setup for the Phase 3 Track E Boltzmann + CMB/Lensing/BAO/SNe toolchain.
# Clones exact pinned upstream commits into ${COSMO_TOOLS_DIR:-/tmp/cosmo_tools},
# applies tools/cosmo_boltzmann/class_unimodular_diffusion.patch, creates the uv venv,
# compiles modified CLASS + classy, and runs physical validation.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLS_DIR="${COSMO_TOOLS_DIR:-/tmp/cosmo_tools}"
mkdir -p "$TOOLS_DIR"

clone_pinned() {
  local name="$1" url="$2" sha="$3"
  if [ ! -d "$TOOLS_DIR/$name" ]; then
    git clone "$url" "$TOOLS_DIR/$name"
  fi
  git -C "$TOOLS_DIR/$name" fetch --all --tags >/dev/null 2>&1 || true
  git -C "$TOOLS_DIR/$name" checkout "$sha"
}

clone_pinned "class_public"      "https://github.com/lesgourg/class_public.git"            "9c8c7f6fa9db61d82859cd381b62ecfd360eb554"
clone_pinned "planck-lite-py"    "https://github.com/heatherprince/planck-lite-py.git"     "2c0d0f67e59ce781654cf62dd7fb10757b0e60be"
clone_pinned "planck_PR4_lensing" "https://github.com/carronj/planck_PR4_lensing.git"      "e08f1dc256f0c442662a708eb22e2cb488408fee"
clone_pinned "act_dr6_lenslike"  "https://github.com/ACTCollaboration/act_dr6_lenslike.git" "5d54308ec60acbf545fd4e46a10091cc6f8a2237"
clone_pinned "DES-SN5YR"         "https://github.com/des-science/DES-SN5YR.git"            "c9a4fcafc4cbd19bd750dee47fc76194a45c181f"

# Apply the unimodular diffusion C/Cython patch if not already applied
if git -C "$TOOLS_DIR/class_public" apply --check "$SCRIPT_DIR/class_unimodular_diffusion.patch" 2>/dev/null; then
  git -C "$TOOLS_DIR/class_public" apply "$SCRIPT_DIR/class_unimodular_diffusion.patch"
else
  echo "Patch already applied (or working tree modified) in $TOOLS_DIR/class_public."
fi

# Create Python environment via uv
if [ ! -d "$TOOLS_DIR/venv" ]; then
  uv venv "$TOOLS_DIR/venv"
fi
uv pip install --python "$TOOLS_DIR/venv/bin/python" \
  numpy scipy sympy cython setuptools camb cobaya py-bobyqa getdist matplotlib pandas \
  "$TOOLS_DIR/planck_PR4_lensing"

# Build libclass.a and Python classy extension
make -C "$TOOLS_DIR/class_public" -j"$(nproc)" libclass.a
(cd "$TOOLS_DIR/class_public/python" && "$TOOLS_DIR/venv/bin/python" setup.py build_ext --inplace)

# Run quick physical validation
"$TOOLS_DIR/venv/bin/python" "$SCRIPT_DIR/check_physics.py"
echo "Done! Toolchain ready in $TOOLS_DIR."

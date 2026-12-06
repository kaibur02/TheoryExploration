#!/usr/bin/env bash
# Run in scratch space because the Python scripts write JSON beside themselves.
set -u
set -o pipefail

repo_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd) || exit 1
scratch=$(mktemp -d /tmp/theoryexp-verify.XXXXXXXX) || exit 1
trap 'rm -rf -- "$scratch"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
export UV_CACHE_DIR="$scratch/uv-cache"
python=(uv run --no-project --with numpy --with scipy --with sympy python3)
cosmo_tools=/tmp/cosmo_tools

cd -- "$scratch" || exit 1
shopt -s nullglob
scripts=("$repo_root/research_notes/Bridging theories of cosmic origin/bridge_calc.py"
         "$repo_root"/research_notes/*/track*_verify.py)
failed=0

for source in "${scripts[@]}"; do
    script=${source##*/}
    args=()
    interpreter=("${python[@]}")
    if [[ $script == bridge_calc.py ]]; then
        args=(--quick)
    elif [[ $script == trackE_verify.py && -x $cosmo_tools/venv/bin/python &&
            -d $cosmo_tools/class_public/python && -f $cosmo_tools/trackE_full_fits.json ]]; then
        interpreter=("$cosmo_tools/venv/bin/python")
    fi

    log="${script%.py}.log"
    if cp -- "$source" "$script" &&
        systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
            timeout 1800 nice -n 10 ionice -c3 "${interpreter[@]}" "$script" "${args[@]}" \
            >"$log" 2>&1; then
        printf 'PASS %s\n' "$script"
        if [[ $script == trackE_verify.py ]] &&
            ! rg -q '^--- 3\. Live Modified-CLASS / CAMB validation' "$log"; then
            printf 'SKIP %s live CLASS checks (Boltzmann environment unavailable)\n' "$script"
        fi
    else
        rc=$?
        printf 'FAIL %s (exit %d)\n' "$script" "$rc"
        if [[ -f $log ]]; then
            tail -n 12 -- "$log"
        fi
        failed=1
    fi
done

exit "$failed"

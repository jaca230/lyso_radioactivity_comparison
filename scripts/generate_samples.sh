#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
workspace="$(cd "${script_dir}/.." && pwd)"

geometry="/workdir/baseline_geometry.gdml"
tagger="/workdir/radioactivity/tag_lyso_radsource.py"
g4pioneer="/simulation/docker/install/bin/G4Pioneer"
events=100
mode="all"
source_type="LYSO"
dry_run=false

usage() {
   cat <<EOF
Usage:
  $(basename "$0") [options]

Generate radioactivity-only ROOT files for LYSO source model comparisons.

Options:
  -g, --geometry PATH     Input GDML geometry to tag.
  -n, --events N          Number of events per selected model. Default: ${events}
  -m, --mode MODE         all, compact, rdm, empirical, am241, emma-am241.
                         Default: ${mode}
  -s, --source-type NAME  RadSource label to inject. Default: ${source_type}
  -p, --g4pioneer PATH    G4Pioneer executable. Default: ${g4pioneer}
      --tagger PATH       Tagging script. Default: ${tagger}
      --dry-run           Print commands without running them.
  -h, --help              Show this help.

Outputs:
  ${workspace}/outputs/compact_lu176.root
  ${workspace}/outputs/rdm_lu176.root
  ${workspace}/outputs/empirical_beta_gamma.root
  ${workspace}/outputs/am241_alpha.root
  ${workspace}/outputs/emma_am241_source.root
EOF
}

while [[ $# -gt 0 ]]; do
   case "$1" in
      -g|--geometry)
         geometry="$2"
         shift 2
         ;;
      -n|--events)
         events="$2"
         shift 2
         ;;
      -m|--mode)
         mode="$2"
         shift 2
         ;;
      -s|--source-type)
         source_type="$2"
         shift 2
         ;;
      -p|--g4pioneer)
         g4pioneer="$2"
         shift 2
         ;;
      --tagger)
         tagger="$2"
         shift 2
         ;;
      --dry-run)
         dry_run=true
         shift
         ;;
      -h|--help)
         usage
         exit 0
         ;;
      *)
         echo "Unknown option: $1" >&2
         echo "Run $(basename "$0") --help for usage." >&2
         exit 2
         ;;
   esac
done

case "${mode}" in
   all|compact|rdm|empirical|am241|emma-am241) ;;
   *)
      echo "Unknown mode: ${mode}" >&2
      echo "Expected one of: all, compact, rdm, empirical, am241, emma-am241" >&2
      exit 2
      ;;
esac

if [[ ! "${events}" =~ ^[0-9]+$ ]] || [[ "${events}" -lt 1 ]]; then
   echo "--events must be a positive integer" >&2
   exit 2
fi

if [[ ! -f "${geometry}" ]]; then
   echo "Input geometry does not exist: ${geometry}" >&2
   exit 1
fi

if [[ ! -f "${tagger}" ]]; then
   echo "Tagger script does not exist: ${tagger}" >&2
   exit 1
fi

if [[ ! -x "${g4pioneer}" ]]; then
   echo "G4Pioneer executable does not exist or is not executable: ${g4pioneer}" >&2
   exit 1
fi

mkdir -p "${workspace}/outputs/rendered_macros"

tagged_geometry="${workspace}/outputs/lyso_radsource_geometry.gdml"

render_macro() {
   local template="$1"
   local rendered="$2"
   sed "s/@EVENTS@/${events}/g" "${template}" > "${rendered}"
}

run_macro() {
   local label="$1"
   local template="$2"
   local rendered="${workspace}/outputs/rendered_macros/${label}.mac"

   render_macro "${template}" "${rendered}"

   if [[ "${dry_run}" == true ]]; then
      printf '  (cd %q && %q %q)\n' "${workspace}" "${g4pioneer}" "${rendered}"
      return
   fi

   echo "Running ${label}: ${rendered}"
   (cd "${workspace}" && "${g4pioneer}" "${rendered}")
}

echo "Workspace      : ${workspace}"
echo "Input geometry : ${geometry}"
echo "Tagged geometry: ${tagged_geometry}"
echo "Events/model   : ${events}"
echo "Mode           : ${mode}"

if [[ "${dry_run}" == true ]]; then
   echo
   echo "Dry run. Commands:"
   printf '  python %q %q %q --source-type %q\n' \
      "${tagger}" "${geometry}" "${tagged_geometry}" "${source_type}"
else
   python "${tagger}" "${geometry}" "${tagged_geometry}" --source-type "${source_type}"
fi

case "${mode}" in
   all|compact)
      run_macro compact_lu176 "${workspace}/macros/compact_lu176.mac.in"
      ;;
esac

case "${mode}" in
   all|rdm)
      run_macro rdm_lu176 "${workspace}/macros/rdm_lu176.mac.in"
      ;;
esac

case "${mode}" in
   all|empirical)
      run_macro empirical_beta_gamma "${workspace}/macros/empirical_beta_gamma.mac.in"
      ;;
esac

case "${mode}" in
   all|am241)
      run_macro am241_alpha "${workspace}/macros/am241_alpha.mac.in"
      ;;
esac

case "${mode}" in
   all|emma-am241)
      run_macro emma_am241_source "${workspace}/macros/emma_am241_source.mac.in"
      ;;
esac

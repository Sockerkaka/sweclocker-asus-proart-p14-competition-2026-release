#!/usr/bin/env bash
# External orchestration, not code embedded in a profile.
set -u
if [ "$#" -ne 4 ]; then
    printf 'Usage: bash rf-workflow.sh PYTHON NEW_OUTPUT_ROOT HOST REVISION\n' >&2
    exit 2
fi
python_path=$1
output_root=$2
host_label=$3
revision=$4
mkdir -- "$output_root" || exit 1
run_command() {
    result_name=$1
    shift
    "$python_path" -m hardware_benchmark "$@" > "$output_root/$result_name"
    code=$?
    if [ "$code" -ne 0 ]; then
        printf 'Command exited %s; inspect %s\n' "$code" "$output_root" >&2
        exit "$code"
    fi
}
run_command presets.json rf-profile list
run_command created.json rf-profile export-preset repeatability --output "$output_root/profile.json"
run_command validation.json rf-profile validate "$output_root/profile.json"
run_command preview.json rf-experiment preview "$output_root/profile.json"
run_command execution.json rf-experiment run "$output_root/profile.json" --output-dir "$output_root/run" --host-label "$host_label" --source-revision "$revision"
run_command export.json rf-experiment export "$output_root/run/evidence" --output-dir "$output_root/rebuilt"

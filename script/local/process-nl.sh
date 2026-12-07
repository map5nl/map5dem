#!/bin/bash
#
# Generate all dem outputs for region.
#
# Author: Just van den Broecke - 2022-2026
#

DOCKER_SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

SOURCES="nl-5m nl-05m"

pushd "${DOCKER_SCRIPT_DIR}"
  ./process.sh ${SOURCES}
popd

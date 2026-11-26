#!/bin/bash
#
# Generate all dem outputs for region.
#
# Author: Just van den Broecke - 2022-2026
#

DEM_TOOLS_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

SOURCES="nl-5m nl-05m"

pushd "${DEM_TOOLS_DIR}"
  ./dem-process.sh ${SOURCES}
popd

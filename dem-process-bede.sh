#!/bin/bash
#
# Generate all DEM outputs for BE+DE in greater NL area.
#
# Author: Just van den Broecke - 2022-2026
#

DEM_TOOLS_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

SOURCES_BE="bewallonie-05m bewallonie-5m beflanders-1m beflanders-05m beflanders-5m"
SOURCES_DE="denrw-1m denrw-05m denrw-5m deniedersachsen-1m deniedersachsen-05m deniedersachsen-5m"

SOURCES="${SOURCES_BE} ${SOURCES_DE}"

pushd "${DEM_TOOLS_DIR}"
  ./dem-process.sh ${SOURCES}
popd

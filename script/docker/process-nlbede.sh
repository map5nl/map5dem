#!/bin/bash
#
# Generate all dem outputs for NL+BE+DE in greater NL area.
#
# Author: Just van den Broecke - 2022-2026
#

DOCKER_SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

SOURCES_NL="nl-5m nl-05m"
SOURCES_BE="bewallonie-05m bewallonie-5m beflanders-1m beflanders-05m beflanders-5m"
SOURCES_DE="denrw-1m denrw-05m denrw-5m deniedersachsen-1m deniedersachsen-05m deniedersachsen-5m"
SOURCES_NLBEDE="nlbede-05m nlbede-5m"

SOURCES="${SOURCES_NL} ${SOURCES_BE} ${SOURCES_DE} ${SOURCES_NLBEDE}"

pushd "${DOCKER_SCRIPT_DIR}"
  ./process.sh ${SOURCES}
popd

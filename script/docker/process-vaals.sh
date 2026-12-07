#!/bin/bash
#
# Generate all dem outputs for region.
#
# Author: Just van den Broecke - 2022-2026
#

DOCKER_SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

SOURCES_NL="nlvaals-5m nlvaals-05m"
SOURCES_BE="bewallonievaals-05m bewallonievaals-5m beflandersvaals-1m beflandersvaals-05m beflandersvaals-5m"
SOURCES_DE="denrwvaals-1m denrwvaals-05m denrwvaals-5m"
SOURCES_NLBEDE="nlbedevaals-05m nlbedevaals-5m"

SOURCES="${SOURCES_NL} ${SOURCES_BE} ${SOURCES_DE} ${SOURCES_NLBEDE}"

pushd "${DOCKER_SCRIPT_DIR}"
  ./process.sh ${SOURCES}
popd

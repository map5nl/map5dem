#!/bin/bash
#
# Process DEM sources using their source Justfiles.
# Sources are defined in process/sources. Each with an Area and Resolution.
# The source id contains both: nlvaals-05m is 'nlvaals' are in reso 50cm.
#
# Author: Just van den Broecke - 2026
#
PROCESS_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
#CATALOG_DIR="${PROCESS_DIR}/../catalog"
#
echo "PROCESS_DIR=${PROCESS_DIR}"

function usage() {
  echo "Usage: $0 nlmuiden-5m [nlmuiden-05m]..." && exit 1
}

SOURCES="${@}"
[[ -z ${SOURCES} ]] && usage


pushd ${PROCESS_DIR}
  for SOURCE in ${SOURCES}
  do
    echo "Processing ${SOURCE}"

    # https://linuxize.com/post/bash-split-string/
    IFS="-" read -r AREA RESOLUTION <<< "${SOURCE}"

    # Sources are organized in subdirs relative to process/ dir: 'sources/AREA/RESOLLUTION'
    just -f ../catalog/${AREA}/${RESOLUTION}/Justfile
  done
popd

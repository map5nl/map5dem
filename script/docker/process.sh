#!/bin/bash
#
# Process DEM sources using their source Justfiles.
# Sources are defined in process/sources. Each with an Area and Resolution.
# The source id contains both: nlvaals-05m is 'nlvaals' are in reso 50cm.
#
# Author: Just van den Broecke - 2022-2026
#

DOCKER_SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

function usage() {
  echo "Usage: $0 nlvaals-5m [nlvaals-05m]..." && exit 1
}

SOURCES="${@}"
[[ -z ${SOURCES} ]] && usage

pushd "${DOCKER_SCRIPT_DIR}" || error_exit "Cannot enter DOCKER_SCRIPT_DIR=${DOCKER_SCRIPT_DIR}"
  for SOURCE in ${SOURCES}
  do
    # Sources are organized in subdirs relative to process/ dir: 'sources/AREA/RESOLLUTION'
    ./run-docker.sh ./process.sh ${SOURCE}
  done
popd

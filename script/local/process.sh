#!/bin/bash
#
# Process DEM sources using their source Justfiles.
# Sources are defined in process/sources. Each with an Area and Resolution.
# The source id contains both: nlvaals-05m is 'nlvaals' are in reso 50cm.
#
# Author: Just van den Broecke - 2022-2026
#

LOCAL_SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

function usage() {
  echo "Usage: $0 nlvaals-5m [nlvaals-05m]..." && exit 1
}

SOURCES="${@}"
[[ -z ${SOURCES} ]] && usage

source ${LOCAL_SCRIPT_DIR}/../../env.sh
[[ -z ${DATA_DIR} ]] || [[ ! -d ${DATA_DIR} ]] && echo "DATA_DIR not set nor existing" && exit 1

# Needed as root dir
mkdir -p ${DATA_DIR}/dem

pushd "${LOCAL_SCRIPT_DIR}/../../process" || error_exit "Cannot enter LOCAL_SCRIPT_DIR=${LOCAL_SCRIPT_DIR}"
  for SOURCE in ${SOURCES}
  do
    # Sources are organized in subdirs relative to process/ dir: 'sources/AREA/RESOLLUTION'
    ./process.sh ${SOURCE}
  done
popd

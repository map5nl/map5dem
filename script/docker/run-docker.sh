#!/bin/bash
#
# usage: run-docker.sh "your commandline".
#

DOCKER_SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

source ${DOCKER_SCRIPT_DIR}/../../env.sh
[[ -z ${DATA_DIR} ]] || [[ ! -d ${DATA_DIR} ]] && echo "DATA_DIR not set nor existing" && exit 1

# Needed as root dir
mkdir -p ${DATA_DIR}/dem

echo "START $(date) docker cmd: ${@} DATA_DIR=${DATA_DIR}"
docker run --rm  --name map5dem -e DATA_DIR=/data -v "${DATA_DIR}:/data" -it map5/map5dem:latest "${@}"
echo "END $(date) - docker cmd: ${@}"

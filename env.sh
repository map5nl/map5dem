#!/usr/bin/env bash
# Sets global env vars based on host-name
# Needed for various host-dependent configs.

export HOST_UID=$(id -u)
export HOST_GID=$(id -g)
export HOST_UID_GID="${HOST_UID}:${HOST_GID}"

export VAR_DIR="/var/map5"
export DATA_DIR="${VAR_DIR}/data"

# Set host-dependent vars
case "${HOSTNAME}" in
    # map5topo development server
    "MAP5TOPO")
        GIT_DIR="/home/madmin/git"
        MAP_AREA=${MAP_DEM_AREA:-nl}
        ;;
    # map5.nl official test server
    "MAP5TEST")
        GIT_DIR="/home/madmin/map5dem.git"
        MAP_AREA=${MAP_DEM_AREA:-nlbede}
        ;;
    # Just's Mac
    "savu")
        GIT_DIR="/Users/just/project/map5/map5dem.git"
        DATA_DIR="${GIT_DIR}/data"
        MAP_AREA=${MAP_DEM_AREA:-nlmuiden}
        ;;
# PLACE HERE THE RESULT 'hostname' on your system, basically your GIT root dir
# for the map5topo GH repo.
#    "myhost")
#        DEPLOY_SERVER="local"
#        GIT_DIR="/your/map5topo/git root/dir/git"
#        ;;
    *)
        echo "Your host ${HOSTNAME} is unknown - PLEASE ADD YOUR HOSTNAME IN git/env.sh - exit"
        exit 1
esac

# default
MAP_DEM_AREA=${MAP_DEM_AREA:-nlmuiden}

# DEM specific
export DEM_DATA_PATH="dem/output/${MAP_DEM_AREA}"
export DEM_DATA_DIR="${DATA_DIR}/${DEM_DATA_PATH}"

echo "env.sh: MAP_DEM_AREA=${MAP_DEM_AREA} DEM_DATA_DIR=${DEM_DATA_DIR}"

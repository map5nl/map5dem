#!/bin/bash
#
# Generic entry Docker Container: override with specific commands and args.
#
cd /app/process
source pixi-env.sh

exec "$@"

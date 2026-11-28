#!/bin/bash
#
# Generic entry Docker Container: override with specific commands and args.
#
source pixi-env.sh

exec "$@"

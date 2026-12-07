# Processing with Docker

This dir contains shorthand scripts to process specific areas using a local Pixi environment.

NB first setup Pixi:

* install Pixi once
* `cd process` and do:  `pixi install -e default`.
* `pixi shell`

Specific scripts:

* `process.sh` - generic command to process a source via its 'Justfile'

Shorthand for some areas:

* `process-nlvaals.sh` - process Vaals area (NL) (5m and 50cm) into hillshade+contours, USE FOR TESTING!

# Processing with Docker

This dir contains shorthand scripts to process specific areas using the Docker Image.

You may run any command using the Docker Image as it e.g. includes a full GDAL installation. 

* `./run-docker.sh gdalinfo /data/dem/output/nlvaals/5m/hillshade.tif`
* `./run-docker.sh /bin/bash` - interactive shell in Docker Container

Specific scripts:

* `process.sh` - generic command to process a source via its 'Justfile'

Shorthand for some areas:

* `process-nl.sh` - process all of NL (5m and 50cm) into hillshade+contours
* `process-nlvaals.sh` - process Vaals area (NL) (5m and 50cm) into hillshade+contours, USE FOR TESTING!
* `process-vaals.sh` - process all of Vaals area (NL+BE+DE) (5m and 50cm) into hillshade+contours
* `process-nlbede.sh` - process ALL OF NL+BE+DE (5m and 50cm) into hillshade+contours LONG!

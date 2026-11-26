# map5dem - hillshade and contours raster DEMs

This repo contains all scripts to download and create DEM products
from raw DTM GeoTIFF data. 

For now geared at Dutch Height DEM terrain data plus neighbor-countries (BE, DE).
But the toolset is meant to be generric for any DTM data worldwide.

In broad lines the processing is as follows:

* downloading DTM GeoTIFF files
* preparing the GeoTIFF, possibly fill holes, compressing files and more
* create hillshade (Dutch 'schaduwkaart') GeoTIFFs
* create contour lines ('hoogtelijnen') vector (SQL) data

Note that Vector elevation tiles (`terrarium` RGB-encoded) are prepared via the external [Mapterhorn](https://mapterhorn.com/) project.

## Inspiration

`map5dem` is meant to generate raster-hillshade.

Lots of inspiration came from the [Mapterhorn](https://mapterhorn.com/) project which serves a similar purpose, but
for DEM tiles in `terrarium` RGB encoded tiles, to be used in Vector Tiling apps like MapLibre.
We also have contributed to Mapterhorn for the latest AHN 50cm: https://github.com/mapterhorn/mapterhorn/pull/287.

It was considered to add raster-hillshade to Mapterhorn, but as the raster end-products tend to be
very specific, it was considered better to develop a separate repo for now. 

## Catalog

The `catalog` dir contains entities, "Sources", with their DTM file-sources and processing steps.

See `catalog/<area-name>/<resolution>`. A Source is mostly a country and area and a resolution.
Each has a `Justfile` which lists the process-steps needed. Some Sources are input
for other Sources, mainly for resampling resolutions. 

## Processing Sources

Under `process/` are the processing tools as Python files. Many will call on GDAL for processing like hillshade and reprojection, "warping".
Most `.py` files have a `main()` entry. They are called in order determined by each Justfile from a Source.
The main command to start a process-chain/pipeline is

```bash 
  just -f catalog/${AREA}/${RESOLUTION}/Justfile
  
  # e.g.
  just -f catalog/nlmuiden/05m/Justfile
  
```

## Specifics for Greater NL

* NL - AHN5 + AHN6 in 0.5m and 5m Link: https://www.ahn.nl/dataroom 
* BE - Flanders: *Digitaal Hoogtemodel Vlaanderen II, DTM, raster, 1m - versie 2014.01* - projection: EPSG:31370 Lambert 1972 . Link: www.vlaanderen.be/datavindplaats
* BE - Wallonie: *Relief de la Wallonie - Modèle Numérique de Terrain 2021-2022 0.5m* - projection: DTM versie 2021-2022- EPSG:3812 Lambert Belge 2008 . Link: geoportail.wallonie.be/
* DE - Nordrhein-Westfalen: *Digitales Geländemodell - Rasterweite 1 m* - DTM versie 2022-2025 - projection: EPSG:25832 - Link: www.opengeodata.nrw.de
* DE - Niedersachsen: *Digitales Geländemodell 1m - DGM1* - projection: EPSG:25832  - Link: www.lgln.niedersachsen.de

**Resolutions**

* AHN 5m en 0.5m
* BE Wallonie (`bewallonie`): 05m - Vlaanderen (`beflanders`: 1m
* DE NRW (`denrw`) en Niedersachsen (`deniedersachsen`) - both 1m


## Installation

[Pixi](https://pixi.prefix.dev) is used as package and dependency manager for both Python and non-Python libraries and tools.
See the [pyproject.toml](process/pyproject.toml) file. Steps:

* install Pixi, see: https://pixi.prefix.dev/latest/
* `cd process` and do:  `pixi install -e default`.
* `pixi shell`

### Execution

Standard execution is: `./process.sh <catalog source entry> <catalog source entry>...`
where `<catalog source entry>` = `<area>-<resolution>` like `nlvaals-5m`.

But best is to first test your installation.

### Test Installation

* set `export DATA_DIR=git/data` - or to any data output dir 
* NB : `${DATA_DIR}/dem` must exist.
* `cd git/process`
* `python download.y nlvaals-5m` - test individual steps
* `just  -f ../catalog/nlvaals/5m/Justfile` OR
* `./process.sh nlvaals-5m`
* verify input and output dirs under in `git/data/dem/*/nlvaals/5m`

## Docker

Although all can be executed using `Pixi` locally, there is also a Dockerfile. 
This is the most portable way.

Build: `./build-docker.sh`,

### Scripts

These execute using the Docker Image.

* dem-process.sh - generic command to process a source via its 'Justfile'
* dem-process-nl.sh - process all of NL (5m and 50cm) into hillshade+contours
* dem-process-vaals.sh - process all of Vaals area (NL+BE+DE) (5m and 50cm) into hillshade+contours
* dem-process-nlbede.sh - process ALL OF NL+BE+DE (5m and 50cm) into hillshade+contours LONG!

You may run any command using the GDAL Docker Image. 

* `./run-docker.sh gdalinfo /data/output/nl/5m/hillshade.tif`
* `./run-docker.sh /bin/bash # interactive shell in Docker Container`

## Links

* https://github.com/map5nl/map5topo/issues/96
* https://blog.cleverelephant.ca/2015/02/geotiff-compression-for-dummies.html
* https://blog.mastermaps.com/2012/07/terrain-mapping-with-mapnik.html
* https://gis.stackexchange.com/questions/144535/creating-transparent-hillshade
* https://www.kreidefossilien.de/en/miscellaneous/custom-hillshading-for-osmand
* https://github.com/clhenrick/gdal_hillshade_tutorial
* https://github.com/FreemapSlovakia/freemap-mapnik/tree/develop/shading-scripts

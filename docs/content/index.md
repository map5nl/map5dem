---
title: map5dem
---

# Introduction

`map5dem` provides components to download DEM sources and derive products from these like hillshade rasters (GeoTIFF) and contour-lines vector data.

![map5topo HQ screenshot](assets/images/map5topo-hq1.jpg)

*[map5topo](https://map5topo.nl) HQ screenshot*

As an extensible processing toolset supported by a [catalog](https://github.com/map5nl/map5dem/tree/main/catalog) of DEM sources `map5dem` is meant to be generic for any DEM data worldwide.
An example catalog and convenience scripts are provided for Dutch Height DEM terrain data (AHN DTM) plus neighbor-countries (Belgium, Germany) as
these were the origins of `map5dem`.

Summarizing, processing is as follows:

* download DTM GeoTIFF files
* prepare "clean" GeoTIFFs: fill holes, fix projections, compress and more...
* create hillshade (Dutch 'schaduwkaart') GeoTIFFs
* create contour lines ('hoogtelijnen') vector (SQL) data

So the end-products are hillshade maps as (raster) GeoTIFF files and contour lines as vector files.

!!! Mapterhorn

    Note that **Vector** elevation tiles (`terrarium` RGB-encoded) are prepared via the external [Mapterhorn](https://mapterhorn.com/) project. 

## Inspiration

Lots of inspiration for the internal design came from the [Mapterhorn](https://mapterhorn.com/) project. 
That project serves a similar purpose, but for DEM "elevation" Vector tiles in `terrarium` RGB encoded format. 
These tiles are to be used in Vector Tiling apps like made with MapLibre.
We work closely together with Mapterhorn, for example contributing to Mapterhorn for the latest AHN 50cm: https://github.com/mapterhorn/mapterhorn/pull/287.
As for source data download/cleanup like filling holes we share common goals and designs.

Possibly in the future this repo may become part of Mapterhorn, like a sub-project/repo ("Rasterhorn"?)

## Catalog

The [catalog](https://github.com/map5nl/map5dem/tree/main/catalog) dir contains entities, 
"Sources", with their DEM (mostly DTM) file-sources and processing steps.

The naming convention for a Source-dir is: `catalog/<area-name>/<resolution>`. A Source is mostly a country+area+resolution.
For example: [catalog/nlvaals/5m](https://github.com/map5nl/map5dem/tree/main/catalog/nlvaals/5m/).
Each has a [Justfile](https://just.systems/) which lists the process-steps needed like a pipeline. 
For example [catalog/nlvaals/5m/Justfile](https://github.com/map5nl/map5dem/tree/main/catalog/nlvaals/5m/Justfile).

Some Sources serve as input for other Sources, mainly for resampling (up/down) to other resolutions and for combining areas. 
For example [nlbede/0m](https://github.com/map5nl/map5dem/blob/main/catalog/nlbede/5m/Justfile) will merge hillshades and DTMs already processed for 
NL (Dutch), BE (Belgium) and DE (Germany) to create a single 5m hillshade GeoTIFF, plus contour-lines for the "Greater Dutch" bounding box.

This makes `map5dem` a very flexible toolset to create hillshade files and contour-lines for (your) specific area of interest.

## Processing

Under [process/](https://github.com/map5nl/map5dem/tree/main/process) are the processing tools, mainly as Python files. 
Many will call on [GDAL](https://gdal.org) commands for processing like hillshade and reprojection, "warping".
Most `.py` files have a `main()` entry. They are called in the order determined by the Justfile of a Source (see above).

![map5topo hillshade screenshot](assets/images/map5topo-hill1.jpg)

*[map5topo hillshade](https://map5topo.nl) screenshot*

Python scripts are used i.s.o. of direct GDAL commands in Shell/Bash scripts. 
This allows for more detailed control like error-checking/handling and in particular for parallel (multi-) processing.

!!! example "Invoke Processing"

    A processing chain/pipeline is started via a catalog source's `Justfile`.

    ```bash 
      # main command to start a process-chain/pipeline
      just -f catalog/${AREA}/${RESOLUTION}/Justfile
      
      # example
      just -f catalog/nlmuiden/05m/Justfile
    ```

### Just?

[Just](https://just.systems/), what's in a name? ;-), is a commandline-runner similar to `Make`. `Justfiles` as used here provide a 
sequence of `python` script-commands. Just is used more and more in DevOps and Rust, Python, and Go projects.

## Specifics for Greater NL

* NL - AHN5 + AHN6 in 0.5m and 5m Link: https://www.ahn.nl/dataroom 
* BE - Flanders: *Digitaal Hoogtemodel Vlaanderen II, DTM, raster, 1m - versie 2014.01* - projection: EPSG:31370 Lambert 1972 . Link: www.vlaanderen.be/datavindplaats
* BE - Wallonie: *Relief de la Wallonie - Modèle Numérique de Terrain 2021-2022 0.5m* - projection: DTM versie 2021-2022- EPSG:3812 Lambert Belge 2008 . Link: geoportail.wallonie.be/
* DE - Nordrhein-Westfalen: *Digitales Geländemodell - Rasterweite 1 m* - DTM versie 2022-2025 - projection: EPSG:25832 - Link: www.opengeodata.nrw.de
* DE - Niedersachsen: *Digitales Geländemodell 1m - DGM1* - projection: EPSG:25832  - Link: www.lgln.niedersachsen.de

### Resolutions

* AHN 5m en 0.5m
* BE Wallonie (`bewallonie`): 05m - Vlaanderen (`beflanders`: 1m
* DE NRW (`denrw`) en Niedersachsen (`deniedersachsen`) - both 1m

## Installation

[Pixi](https://pixi.prefix.dev) is used as package and dependency manager for both Python and non-Python libraries and tools.
See the [pyproject.toml](https://github.com/map5nl/map5dem/blob/main/process/pyproject.toml) file. 

Installation steps:

* install Pixi, see: https://pixi.prefix.dev/latest/, on Mac via Homebrew.
* `cd process` and do:  `pixi install -e default`.
* `pixi shell`

NB the easiest is to use Docker with the [map5/map5dem Image](https://hub.docker.com/repository/docker/map5/map5dem/general), see below.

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
This is the easiest most portable way that we recommend.

Build: `./build-docker.sh`,

There is also a hosted Docker Image on https://hub.docker.com/repository/docker/map5/map5dem/general.

### Scripts

These execute using the Docker Image and are present under [script/docker](https://github.com/map5nl/map5dem/tree/main/script/docker)

* `process.sh` - generic command to process a source via its 'Justfile'
* `process-nl.sh` - process all of NL (5m and 50cm) into hillshade+contours
* `process-nlvaals.sh` - process Vaals area (NL) (5m and 50cm) into hillshade+contours, USE FOR TESTING!
* `process-vaals.sh` - process all of Vaals area (NL+BE+DE) (5m and 50cm) into hillshade+contours
* `process-nlbede.sh` - process ALL OF NL+BE+DE (5m and 50cm) into hillshade+contours LONG!

You may run any command using the Docker Image as it e.g. includes a full GDAL installation. 

* `./run-docker.sh gdalinfo /data/dem/output/nlvaals/5m/hillshade.tif`
* `./run-docker.sh /bin/bash` - interactive shell in Docker Container

## Links

* https://github.com/map5nl/map5topo/issues/96
* https://blog.cleverelephant.ca/2015/02/geotiff-compression-for-dummies.html
* https://blog.mastermaps.com/2012/07/terrain-mapping-with-mapnik.html
* https://gis.stackexchange.com/questions/144535/creating-transparent-hillshade
* https://www.kreidefossilien.de/en/miscellaneous/custom-hillshading-for-osmand
* https://github.com/clhenrick/gdal_hillshade_tutorial
* https://github.com/FreemapSlovakia/freemap-mapnik/tree/develop/shading-scripts

# map5dem - hillshade and contours raster DEMs

This repo provides components to download and create DEM products (hillshade, contour-lines) from raw DTM GeoTIFF data. 
Find all documentation at https://dem.map5.nl.

For now geared at Dutch Height DEM terrain data plus neighbor-countries (BE, DE).
But the toolset (processing) and the extensible `catalog` is meant to be generic for any DTM data worldwide.

Summarizing, processing is as follows:

* download DTM GeoTIFF files
* prepare "clean" GeoTIFFs: fill holes, fix projections, compress and more...
* create hillshade (Dutch 'schaduwkaart') GeoTIFFs
* create contour lines ('hoogtelijnen') vector (SQL) data

So the end-products are hillshade maps as (raster) GeoTIFF files and contour lines as vector files.
Note that Vector elevation tiles (`terrarium` RGB-encoded) are prepared via the external [Mapterhorn](https://mapterhorn.com/) project.

## Inspiration

Lots of inspiration for the internal design came from the [Mapterhorn](https://mapterhorn.com/) project. 
That project serves a similar purpose, but for DEM "elevation" Vector tiles in `terrarium` RGB encoded format. 
These tiles are to be used in Vector Tiling apps like made with MapLibre.
We work closely together with Mapterhorn, for example contributing to Mapterhorn for the latest AHN 50cm: https://github.com/mapterhorn/mapterhorn/pull/287.
As for source data download/cleanup like filling holes we share common goals and designs.

Possibly in the future this repo may become part of Mapterhorn, like a sub-project/repo ("Rasterhorn"?)

## Installation

Find more extensive documentation at https://dem.map5.nl.

[Pixi](https://pixi.prefix.dev) is used as package and dependency manager for both Python and non-Python libraries and tools.
See the [pyproject.toml](process/pyproject.toml) file. 

## Docker

Although all can be executed using `Pixi` locally, there is also a Dockerfile. 
This is the easiest most portable way that we recommend.

There is also a hosted Docker Image on https://hub.docker.com/repository/docker/map5/map5dem/general.

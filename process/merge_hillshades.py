import sys
import utils
# Use args from config
from config import TIFF_ARGS_CLI, TIFF_TILED_ARGS_CLI, LERC_COMPRESS_ARGS_CLI, GDALADDO_ARGS, GDAL_ADDO_LEVELS

SILENT = False
MOSAIC_ARGS = f'{TIFF_ARGS_CLI} {TIFF_TILED_ARGS_CLI} {LERC_COMPRESS_ARGS_CLI}'

def merge_hillshades(src_tifs, dest_tif):
    src_tifs_args = ''
    for src_tif in src_tifs:
        src_tifs_args += f'-i {src_tif} '

    print(f'merging tif_files {src_tifs_args} to {dest_tif}...')
    # gdal raster mosaic --overwrite --pixel-function mean -i denrw-vaals-05m/hillshade-28992.tif bewallonie-vaals-05m/hillshade-28992.tif nl-vaals-05m/hillshade.tif hillshade-05m.tif 
    utils.run_command(f'gdal raster mosaic --overwrite --pixel-function mean {MOSAIC_ARGS} {src_tifs_args} -o {dest_tif}', silent=SILENT)
    # Add overviews
    print(f'gdaladdo on {dest_tif}..')
    utils.run_command(f'gdaladdo {GDALADDO_ARGS} {dest_tif} {GDAL_ADDO_LEVELS}', silent=SILENT)

    # Make index for serving in e.g. MapServer
    output_dir = utils.get_folder_path(dest_tif)
    print(f'Make index.shp with gdal raster index in {output_dir}')
    utils.run_command(f'cd {output_dir} && gdal raster index --overwrite *.tif index.shp', silent=SILENT)


def main():
    if len(sys.argv) < 3:
        utils.error_exit(
            f'{sys.argv[0]}: wrong number of arguments.\nExample: {sys.argv[0]} denrw-vaals-05m/hillshade-28992.tif bewallonie-vaals-05m/hillshade-28992.tif ... hillshade-05m.tif')

    src_tifs = sys.argv[1:-1]
    src_tif_paths = []
    for src_tif in src_tifs:
        src_tif_path = f'{utils.get_dem_data_dir()}/{src_tif}'
        utils.verify_path(src_tif_path)
        src_tif_paths.append(src_tif_path)

    dest_tif = sys.argv[-1]
    utils.create_folder_for_file(f'{utils.get_dem_data_dir()}/{dest_tif}', False)

    merge_hillshades(src_tif_paths, f'{utils.get_dem_data_dir()}/{dest_tif}')


if __name__ == '__main__':
    main()
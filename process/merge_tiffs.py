import sys
import utils

SILENT = False


def merge_tiffs(src_tifs, dest_tif):
    src_tifs_args = ''
    for src_tif in src_tifs:
        src_tifs_args += f'-i {src_tif} '

    print(f'merging tif_files {src_tifs_args} to {dest_tif}...')
    # gdal raster mosaic --of GTiff --overwrite -b 1 --output-nodata -9999 --pixel-function mean -i beflanders.tif -i deniedersachsen.tif -i denrw.tif -i bewallonie.tif -i nl.tif -o nlbede.tif
    utils.run_command(f'gdal raster mosaic --overwrite -b 1 --output-nodata -9999 --pixel-function mean --of GTiff  {src_tifs_args} -o {dest_tif}', silent=SILENT)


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

    merge_tiffs(src_tif_paths, f'{utils.get_dem_data_dir()}/{dest_tif}')


if __name__ == '__main__':
    main()
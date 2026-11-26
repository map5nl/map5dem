import sys
import utils
from config import GDALDEM_ARGS, GDALADDO_ARGS, GDAL_ADDO_LEVELS
SILENT = False


def hillshade(source):
    vrt_file = f'{utils.get_input_path()}/{source}.vrt'
    output_dir = utils.get_output_path(source)
    utils.create_folder(output_dir, True)
    hillshade_file = f'{output_dir}/hillshade.tif'

    print(f'Creating {hillshade_file}..')
    utils.run_command(
        f'/bin/rm -f {hillshade_file} && gdaldem hillshade {GDALDEM_ARGS} {vrt_file} {hillshade_file}',
        silent=SILENT)

    # Add overviews
    print(f'gdaladdo on {hillshade_file}..')
    utils.run_command(f'gdaladdo {GDALADDO_ARGS} {hillshade_file} {GDAL_ADDO_LEVELS}', silent=SILENT)

    # Make index for serving in e.g. MapServer
    print(f'Make index.shp with gdal raster index in {output_dir}')
    utils.run_command(f'cd {output_dir} && gdal raster index --overwrite *.tif index.shp', silent=SILENT)


def main():
    source = None
    if len(sys.argv) > 1:
        source = sys.argv[1]
        print(f'Hillshading for source={source}...')
    else:
        utils.error_exit(f'{sys.argv[0]}: source argument missing')

    utils.verify_data_dir()

    hillshade(source)


if __name__ == '__main__':
    main()

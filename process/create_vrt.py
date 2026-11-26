import sys
import utils
from config import NO_DATA_VALUE
SILENT = False


def create_vrt(source):
    vrt_file = f'{utils.get_input_path()}/{source}.vrt'
    tif_folder = utils.get_input_path(source)
    if not utils.path_exists(tif_folder):
        utils.error_exit(f'tif_folder file {tif_folder} does not exist')

    print(f'building vrt_file={vrt_file} from folder {tif_folder}...')
    utils.run_command(f'gdalbuildvrt -overwrite -r nearest {vrt_file} {tif_folder}/*.tif', silent=SILENT)


def main():
    source = None
    if len(sys.argv) > 1:
        source = sys.argv[1]
    else:
        utils.error_exit(f'{sys.argv[0]}: source argument missing')

    utils.verify_data_dir()
    create_vrt(source)


if __name__ == '__main__':
    main()

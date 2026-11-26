from glob import glob
import sys
from multiprocessing import Pool
import utils
from config import TIFF_TILED_ARGS, TIFF_ARGS, NO_DATA_ARGS, LERC_COMPRESS_ARGS

SILENT = False

def normalize(filepath, srs):
    filepath_in = f'{filepath}.bak'
    filepath_out = filepath
    srs_arg = ''
    if srs is not None:
        srs_arg = f'-a_srs {srs}'

    utils.run_command(f'mv {filepath} {filepath_in}', silent=SILENT)
    utils.run_command(f'export GDAL_CACHEMAX=512; gdal_translate {TIFF_ARGS} {srs_arg} {TIFF_TILED_ARGS} {LERC_COMPRESS_ARGS} "{filepath_in}" "{filepath_out}"', silent=SILENT)
    utils.run_command(f'rm "{filepath_in}"', silent=SILENT)


def main():
    source = None
    srs = None
    if len(sys.argv) > 1:
        source = sys.argv[1]
        print(f'converting to GTiff for source={source}...')
        if len(sys.argv) > 2:
            srs = sys.argv[2]
    else:
        utils.error_exit(f'{sys.argv[0]}: source argument missing')
    
    utils.verify_data_dir()

    filepaths = []
    target_folder = utils.get_input_path(source)
    filepaths += glob(f'{target_folder}/*.tif')

    filepaths = [filepath for filepath in sorted(filepaths)]

    argument_tuples = []
    for filepath in filepaths:
        argument_tuples.append((filepath, srs))

    print(f'num files: {len(argument_tuples)}')
    with Pool() as pool:
        pool.starmap(normalize, argument_tuples, chunksize=1)
            
if __name__ == '__main__':
    main()

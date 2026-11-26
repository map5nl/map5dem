from glob import glob
import sys
import utils
from multiprocessing import Pool

SILENT = False


def set_crs(filepath, crs):
    utils.run_command(f'gdal_edit.py -a_srs {crs} {filepath}', silent=SILENT)


if __name__ == '__main__':

    if len(sys.argv) != 3:
        utils.error_exit(f'wrong number of arguments: usage: {sys.argv[0]} source crs')

    source = sys.argv[1]
    crs = sys.argv[2]

    utils.verify_data_dir()
    target_folder = utils.get_input_path(source)
    utils.verify_path(target_folder)

    filepaths = []
    filepaths += glob(f'{target_folder}/*.tif')
    argument_tuples = []
    for filepath in filepaths:
        argument_tuples.append((filepath, crs))

    with Pool() as pool:
        pool.starmap(set_crs, argument_tuples, chunksize=1)

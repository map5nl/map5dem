import sys
import shutil
import utils
from pathlib import Path
from glob import glob


def extract(source):
    target_folder = utils.get_input_path(source)
    dir_path = str(Path(target_folder).absolute())
    utils.verify_path(dir_path)
    filepath = glob(f'{dir_path}/*.tar')[0]
    utils.verify_path(filepath)

    command = f'tar xf {filepath} -C {dir_path}'
    utils.run_command(command, silent=False)
    utils.verify_path(f'{dir_path}/files')

    tif_filepaths = glob(f'{dir_path}/files/*.tif')
    for tif_filepath in tif_filepaths:
        utils.run_command(f'mv {tif_filepath} {dir_path}', silent=False)
    shutil.rmtree(f'{dir_path}/files')

if __name__ == '__main__':
    source = None
    if len(sys.argv) == 2:
        source = sys.argv[1]
        print(f'extracting tarball of source {source}...')
    else:
        utils.error_exit('Not enough arguments. Usage: extract_tar.py {{source}}')

    utils.verify_data_dir()
    extract(source)

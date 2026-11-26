from glob import glob
import sys
from multiprocessing import Pool
from pathlib import Path
import utils

SILENT = False

def normalize_filename(filepath):
    filepath = str(filepath)
    file_name = filepath.split('/')[-1]
    file_ext = file_name.split('.')[-1]
    file_base_name = filepath.split(f'.{file_ext}')[0]
    new_filepath = f'{file_base_name}.tif'

    try:
        # Odd way of doing but Docker sees .TIF and .tif as same file (case-insensitive?)
        # We cannot directly move the file when using Docker!
        utils.run_command(f'cp {filepath} {new_filepath}.bak', silent=SILENT)
        utils.run_command(f'rm {filepath}', silent=SILENT)
        utils.run_command(f'mv {new_filepath}.bak {new_filepath}', silent=SILENT)
    except FileExistsError:
        print(f"Error: '{new_filepath}' already exists.")
    else:
        print(f'Renamed {filepath} to {new_filepath}')


def main():
    source = None
    if len(sys.argv) > 1:
        source = sys.argv[1]
        print(f'renaming TIFFs for source={source}...')
    else:
        utils.error_exit(f'{sys.argv[0]}: source argument missing')
    
    utils.verify_data_dir()

    target_folder = utils.get_input_path(source)
    dir_path = str(Path(target_folder).absolute())
    filepaths = []
    filepaths += glob(f'{dir_path}/*.TIF')
    filepaths += glob(f'{dir_path}/*.tiff')
    filepaths += glob(f'{dir_path}/*.TIFF')
    filepaths = [(filepath,) for filepath in sorted(filepaths)]

    print(f'num files: {len(filepaths)}')
    with Pool() as pool:
        pool.starmap(normalize_filename, filepaths, chunksize=1)
            
if __name__ == '__main__':
    main()

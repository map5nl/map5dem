import os
import sys
import utils

DOWNLOAD_CMD=utils.get_fullpath('robust-download.sh')


def download(source_dir, target_store):
    if not(os.path.exists(source_dir)):
        utils.error_exit(f'{source_dir} does not exist')

    file_list_path = f'{source_dir}/filelist.txt'
    if not(os.path.exists(file_list_path)):
        utils.error_exit(f'{file_list_path} does not exist')

    urls = []
    with open(f'{file_list_path}') as f:
        urls = [l.strip() for l in f.readlines()]
    j = 0
    for url in urls:
        outfile_name = url.split('/')[-1]
        j += 1
        if j % 100 == 0:
            print(f'downloaded {j} / {len(urls)}')

        command = f'cd {target_store} && {DOWNLOAD_CMD} "{url}" {outfile_name}'

        utils.run_command(command, silent=False)

def main():
    source = None
    if len(sys.argv) == 2:
        source = sys.argv[1]
        print(f'downloading {source}...')
    else:
        utils.error_exit(f'Wrong argument(s). Usage $0 <source id> e.g. nl-5m')

    utils.verify_data_dir()
    target_store = utils.get_input_path(source)
    utils.create_folder(target_store, True)

    print(f'downloading {source} into {target_store}...')
    catalog_dir = utils.get_catalog_path(source)
    download(catalog_dir, target_store)

if __name__ == '__main__':
    main()

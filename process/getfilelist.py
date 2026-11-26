import sys
import json
import requests
import utils


# Specify resources needed for download URL list
AHN5_ITEMS = 'https://api.ellipsis-drive.com/v3/ogc/features/65945b69-81df-4270-97f0-f029033154c1/collections/01170035-93d3-4a38-b04c-8e7be7a7ca78/items'
AHN6_ITEMS = 'https://api.ellipsis-drive.com/v3/ogc/features/0820faae-5240-499b-8486-cf406433cf71/collections/ea8b0597-57fe-4978-8ad7-a53cddb3940a/items'
DE_NIESACHS_ITEMS = 'https://dgm.stac.lgln.niedersachsen.de/collections/dgm1/items?bbox=2.923846,50.438927,7.588657,53.815566&limit=1000'

# Support both AHN 5m and 50cm.
DATASETS = {
    'nl-05m':
        {
            'property': 'Maaiveldmodel (DTM) ½m',
            'collections': [AHN5_ITEMS, AHN6_ITEMS],
            'outfile': 'catalog/nl/05m/filelist.txt'
        },
    'nl-5m':
        {
            'property': 'Maaiveldmodel (DTM) 5m',
            'collections': [AHN5_ITEMS, AHN6_ITEMS],
            'outfile': 'catalog/nl/5m/filelist.txt'
        },
    'deniedersachsen-1m':
        {
            'property': 'assets/dgm1-tif/href',
            'collections': [DE_NIESACHS_ITEMS],
            'outfile': 'catalog/deniedersachsen/1m/filelist.txt'
        }

}
TIFF_URLS = []


def download_files(url, property):
    print(f'downloading {url}...')
    r = requests.get(url)
    if r.status_code != 200:
        raise Exception('Error: could not get JSON from {url}')

    feat_collection = json.loads(r.text)
    features = feat_collection.get('features', [])
    if len(features) == 0:
        print(f'no features - TIFF_URLS count={len(TIFF_URLS)} - ALL DONE')
        return

    for feature in features:
        if '/' in property:
            attrs = property.split('/')
            if len(attrs) == 3:
                TIFF_URLS.append(feature[attrs[0]][attrs[1]][attrs[2]])
        else:
            TIFF_URLS.append(feature['properties'][property])

    print(f'TIFF_URLS count={len(TIFF_URLS)}...')

    # We may have paged responses: check the link elemments
    links = feat_collection.get('links', [])
    for link in links:
        if link.get('rel', None) == 'next':
            download_files(link.get('href'), property)


def main():
    source = ''
    outfile = None
    if len(sys.argv) >= 2:
        source = sys.argv[1]
    bbox = None
    if len(sys.argv) == 3:
        bbox = sys.argv[2]

    if source not in DATASETS:
        utils.error_exit(f'source={source} {len(sys.argv)} args ignored - {sys.argv[0]} (nl-5m|nl-05m) e.g. getfilelist.py nl-5m [bbox]')

    dataset = DATASETS[source]
    property = dataset['property']
    urls = dataset['collections']
    for url in urls:
        print(f'TIFF_URLS count={len(TIFF_URLS)} - START: {url}')
        if bbox:
            url = f'{url}?bbox={bbox}'
        download_files(url, property)

    if len(TIFF_URLS) == 0:
        utils.error_exit('NO TIFF_URLS found')

    outfile = f'{utils.get_catalog_path(source)}/filelist.txt'
    with open(outfile, 'w') as f:
        for tiff_url in sorted(TIFF_URLS):
            if tiff_url.startswith('http'):
                f.write(f'{tiff_url}\n')


if __name__ == '__main__':
    main()

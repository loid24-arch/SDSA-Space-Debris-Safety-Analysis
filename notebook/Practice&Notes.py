from email.header import Header

import pandas as pd
import pathlib
from pathlib import Path
from io import StringIO

'''1.CSV:--------:'''

'''1. Path() – represent a folder or file path.
2. .exists() – check whether a path exists.
3. .is_file() and .is_dir() – distinguish files from folders.
4. .glob() – find files matching a pattern.
5. .rglob() – search recursively through subfolders.
6. .mkdir() – create directories.'''
'''
b'"" = IT is byte
C= encoded
for inspecting the file with first 12 byte:-
for f in all_csv_path.rglob('*.csv'):
    if f.stem.startswith('1'):
            with open(f,'rb') as file:

                raw = file.read(12)
                for i, byte in enumerate(raw):
                    print(i, byte)
            print(repr(f))
            count+=1
print(count)


'''

all_csv_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/raw/')
'''for f in all_csv_path.rglob('*.csv'):
    if f.stem.startswith('1'):

        with open(f,'rb') as file:
            raw = file.read()
            #print(repr(raw[140:180]))
            text = raw[4:].decode('utf-16-le')
            text = text.replace('∰∊', '\n')
            df = pd.read_csv(StringIO(text),header=None)
            df = df.drop(columns=[16])
            df = df.drop(index=582)
            df.columns = [
                'OBJECT_NAME','OBJECT_ID','EPOCH',
                'MEAN_MOTION','ECCENTRICITY','INCLINATION',
                'RA_OF_ASC_NODE','ARG_OF_PERICENTER','MEAN_ANOMALY',
                'EPHEMERIS_TYPE','CLASSIFICATION_TYPE','NORAD_CAT_ID',
                'ELEMENT_SET_NO','REV_AT_EPOCH','BSTAR',
                'MEAN_MOTION_DOT'
                 ]
            df['EPOCH'] = pd.to_datetime(df['EPOCH']) '''
'''
$All data types for this csv file$
OBJECT_NAME                       str
OBJECT_ID                         str
EPOCH                  datetime64[us]
MEAN_MOTION                   float64
ECCENTRICITY                  float64
INCLINATION                   float64
RA_OF_ASC_NODE                float64
ARG_OF_PERICENTER             float64
MEAN_ANOMALY                  float64
EPHEMERIS_TYPE                float64
CLASSIFICATION_TYPE               str
NORAD_CAT_ID                  float64
ELEMENT_SET_NO                float64
REV_AT_EPOCH                  float64
BSTAR                         float64
MEAN_MOTION_DOT               float64
dtype: object
'''

f'''or f in all_csv_path.rglob('*.csv'):
    if f.stem.startswith('2'):

        with open(f,'rb') as file:

            raw = file.read()
            text = raw[4:].decode('utf-16-le')
            print(text[274])
            #text = text.replace('∰∊','\n')
            df = pd.read_csv(StringIO(text), header=None)'''

featured_files_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/features/')
df = pd.read_parquet(featured_files_path / 'orbital_hotspots_features.parquet')

print(df.info())


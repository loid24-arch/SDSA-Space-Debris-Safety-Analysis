import pandas as pd
import pathlib
from pathlib import Path

def satellite_master_merged():
    df1 = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/satcat_master.parquet')
    df2 = pd.read_parquet(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/current_catalog.parquet')

    # Analysis of repeated norad ids and repeated ids;
    """
               Step 1: Determine the relationship
    Repeated IDs	                            Relationship
    Both datasets have 0	                    One-to-one
    SATCAT has 0, Catalog has repeats	        One-to-many
    SATCAT has repeats, Catalog has 0	        Many-to-one
    Both have repeats	                        Potentially many-to-many 

    """

    print("Satcat unique ids:", df1['NORAD_CAT_ID'].nunique())
    print("Current unique ids:", df2['norad_id'].nunique())

    print('Satcat repeated Ids:', df1['NORAD_CAT_ID'].duplicated().sum())
    print('Current repeated Ids:', df2['norad_id'].duplicated().sum())

    # Step Merging the values;
    '''
    left_on: matchig col. from satcat,
    right_on: matchig col. from catalog.
    how='left': keeps all satcat records , even when no mathing catalog record exists.
    '''

    df_merged = pd.merge(df1, df2, left_on='NORAD_CAT_ID', right_on='norad_id', how='left', validate='one_to_one')

    # Verifying the merged dataframe
    print('satcat rows:', len(df1))
    print('catalog.rows:', len(df2))
    print('merged rows:', len(df_merged))

    # Unmatched records
    print('Matched records:', df_merged['norad_id'].notna().sum())
    print("unmatched records:", df_merged['norad_id'].isna().sum())

    # Check repeated norad id
    print("repeated norad ids:", df_merged['NORAD_CAT_ID'].duplicated().sum())

    integrated_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/integrated')

    df_merged.to_parquet(integrated_path / 'Satellite_master_merged.parquet', engine='pyarrow', index=False)

    print('Files Integrated')
#satellite_master_merged()


import pandas as pd
from pathlib import Path


def sort_min_connect():
    df = pd.read_parquet(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/Sort_min.parquet'
    )

    master_df = pd.read_parquet(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/Satellite_master_merged.parquet'
    )

    # Select satellite metadata
    satellite_info = master_df[
        ['NORAD_CAT_ID', 'country', 'OBJECT_TYPE']
    ]

    # Merge Object 1 metadata
    merged_1 = pd.merge(
        df,
        satellite_info,
        left_on='NORAD_CAT_ID_1',
        right_on='NORAD_CAT_ID',
        how='left',
        validate='many_to_one'
    )

    print("Original rows:", len(df))
    print("Merged rows:", len(merged_1))
    print("Matched Object 1:", merged_1['NORAD_CAT_ID'].notna().sum())
    print("Unmatched Object 1:", merged_1['NORAD_CAT_ID'].isna().sum())

    # Rename metadata columns for Object 1
    merged_1 = merged_1.rename(columns={
        'country': 'COUNTRY_1',
        'OBJECT_TYPE': 'OBJECT_TYPE_1'
    }).drop(columns=['NORAD_CAT_ID'])

    # Merge Object 2 metadata
    merged_2 = pd.merge(
        merged_1,
        satellite_info,
        left_on='NORAD_CAT_ID_2',
        right_on='NORAD_CAT_ID',
        how='left',
        validate='many_to_one'
    )

    print("Matched Object 2:", merged_2['NORAD_CAT_ID'].notna().sum())
    print("Unmatched Object 2:", merged_2['NORAD_CAT_ID'].isna().sum())

    # Rename metadata columns for Object 2
    merged_2 = merged_2.rename(columns={
        'country': 'COUNTRY_2',
        'OBJECT_TYPE': 'OBJECT_TYPE_2'
    }).drop(columns=['NORAD_CAT_ID'])

    # Final validation
    print("Final rows:", len(merged_2))
    print("Final columns:", merged_2.shape[1])

    assert len(merged_2) == len(df), "Unexpected row multiplication!"

    # Save integrated dataset
    integrated_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/'
    )

    integrated_path.mkdir(parents=True, exist_ok=True)

    merged_2.to_parquet(
        integrated_path / 'conjunction_integrated.parquet',
        engine='pyarrow',
        index=False
    )

    print("Conjunction integration completed!")


#sort_min_connect()

def Space_track_merge():

    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/spacetrack_cdm_cleaned.parquet')

    master_df = pd.read_parquet(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/Satellite_master_merged.parquet'
    )

    #Selecting meta data from master
    satellite_info = master_df[['NORAD_CAT_ID','country','OBJECT_TYPE']]

    #merge meta data
    merge1 = pd.merge(df,satellite_info,left_on='SAT_1_ID', right_on='NORAD_CAT_ID', how='left', validate='many_to_one')

    #rename meta data
    merge1 = merge1.rename(columns={
        'country': 'COUNTRY_1',
        'OBJECT_TYPE': 'MASTER_OBJECT_TYPE_1'
    }).drop(columns=['NORAD_CAT_ID'])

    merge2= pd.merge(merge1, satellite_info,left_on='SAT_2_ID', right_on='NORAD_CAT_ID', how='left', validate='many_to_one')

    merge2 = merge2.rename(columns={
        'country': 'COUNTRY_2',
        'OBJECT_TYPE': 'MASTER_OBJECT_TYPE_2'
    }).drop(columns=['NORAD_CAT_ID'])

    print("Final rows:", len(merge2))
    print("Final columns:", merge2.shape[1])

    assert len(merge2) == len(df), "Unexpected row multiplication!"
    # Save
    integrated_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/'
    )
    integrated_path.mkdir(parents=True, exist_ok=True)

    merge2.to_parquet(
        integrated_path / 'spacetrack_cdm_integrated.parquet',
        engine='pyarrow',
        index=False
    )

    print("Space-Track CDM integration completed!")
#Space_track_merge()

def validate_integration():
    base = Path('/Users/nitisharathod/PycharmProjects/SDSA/data')
    integrated = base / 'integrated'
    cleaned = base / 'cleaned_ingested_file'

    # Output file, original source file, primary identifier
    datasets = [
        {
            'name': 'Satellite Master',
            'output': 'Satellite_master_merged.parquet',
            'source': 'satcat_master.parquet',
            'key': 'NORAD_CAT_ID'
        },
        {
            'name': 'SOCRATES Conjunctions',
            'output': 'conjunction_integrated.parquet',
            'source': 'Sort_min.parquet',
            'key': None
        },
        {
            'name': 'Space-Track CDM',
            'output': 'spacetrack_cdm_integrated.parquet',
            'source': 'spacetrack_cdm_cleaned.parquet',
            'key': 'CDM_ID'
        },
        {
            'name': 'Orbital History',
            'output': 'orbital_history_integrated.parquet',
            'source': 'trajectory_timeseries.parquet',
            'key': None
        },
        {
            'name': 'Debris Catalog',
            'output': 'debris_integrated.parquet',
            'source': None,
            'key': None
        }
    ]

    print("\n========== SDSA INTEGRATION VALIDATION ==========")

    passed = 0
    failed = 0
    pending = 0

    for item in datasets:
        print(f"\n--- {item['name']} ---")

        output_path = integrated / item['output']

        if not output_path.exists():
            print("PENDING: Integrated file not found.")
            pending += 1
            continue

        try:
            df = pd.read_parquet(output_path)

            print("Shape:", df.shape)

            # Check empty data
            if df.empty:
                raise ValueError("Integrated dataset is empty.")

            # Check duplicated column names
            if df.columns.duplicated().any():
                raise ValueError("Duplicate column names detected.")

            # Check required identifier
            if item['key'] is not None:
                key = item['key']

                if key not in df.columns:
                    raise ValueError(f"Missing required key: {key}")

                if df[key].isna().any():
                    raise ValueError(f"Null values in required key: {key}")

                if df[key].duplicated().any():
                    raise ValueError(f"Duplicate values in unique key: {key}")

            # Compare integrated rows with original source
            if item['source'] is not None:
                source_path = cleaned / item['source']

                if not source_path.exists():
                    raise FileNotFoundError(
                        f"Source file not found: {source_path.name}"
                    )

                source_df = pd.read_parquet(source_path)

                if len(df) != len(source_df):
                    raise ValueError(
                        f"Row count mismatch: source={len(source_df)}, "
                        f"integrated={len(df)}"
                    )

                print("Row preservation: PASS")

            # Check metadata coverage
            if 'MASTER_OBJECT_TYPE_1' in df.columns:
                matched_1 = df['MASTER_OBJECT_TYPE_1'].notna().sum()
                print("Object 1 metadata available:", matched_1, "/", len(df))

            if 'MASTER_OBJECT_TYPE_2' in df.columns:
                matched_2 = df['MASTER_OBJECT_TYPE_2'].notna().sum()
                print("Object 2 metadata available:", matched_2, "/", len(df))

            print("STATUS: PASS")
            passed += 1

        except Exception as e:
            print("STATUS: FAIL")
            print("Reason:", e)
            failed += 1

    print("\n========== SUMMARY ==========")
    print("Passed:", passed)
    print("Failed:", failed)
    print("Pending:", pending)

    if failed == 0 and pending == 0:
        print("ALL INTEGRATION CHECKS PASSED")
    else:
        print("Integration requires review.")


# Call this AFTER all integration functions finish
validate_integration()

def connect_orbital_history():
    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/trajectory_timeseries.parquet')
    master_merge = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/Satellite_master_merged.parquet')

    #print(df.info())
    satellite_info = master_merge[['NORAD_CAT_ID', 'OBJECT_NAME','OBJECT_TYPE']]

    #merge_1:
    merge1 = pd.merge(df, satellite_info, left_on='norad_id',right_on='NORAD_CAT_ID', how='left',validate='many_to_one')

    #Validating merge:
    print('Org. rows:',len(df))
    print('merge rows:',len(merge1))
    print('matching obser.:',merge1['NORAD_CAT_ID'].notna().sum())
    print('unmatched obser.:',merge1['NORAD_CAT_ID'].isna().sum())

    assert len(df) == len(merge1)

    integrated_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/'
    )

    merge1.to_parquet(
        integrated_path / 'orbital_history_integrated.parquet',
        engine='pyarrow',
        index=False
    )
    print('Orbital history integrated data saved to file')
#connect_orbital_history()

def debris_merge():
    ''' WE WILL USE CONCAT FOR THIS BECAUSE WE ARE NOW TALKING ABOUT MERGING 4 FILES WITH TOTAL OF 16000+
    RECORD'S AND THIS WILL BE A HEADACHE. '''

    ingested_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file')

    df1 = pd.read_parquet(ingested_path/'Cosmos_2251_debris.parquet')
    df2 = pd.read_parquet(ingested_path/'Fengyun_C_debris.parquet')
    df3 = pd.read_parquet(ingested_path/'Iridium_33_debris.parquet')
    df4 = pd.read_parquet(ingested_path/'unknown.parquet')

    '''print(df1.info())
    print(df2.info())
    print(df3.info())
    print(df4.info())'''

    df1['SOURCE_GROUP'] = 'Cosmos_2251'
    df2['SOURCE_GROUP'] = 'Fengyun_C_debris'
    df3['SOURCE_GROUP'] = 'Iridium_33_debris'
    df4['SOURCE_GROUP'] = 'unknown'

    debris_integrated = pd.concat([df1, df2, df3, df4],ignore_index=True)

    print('integrated shape:', debris_integrated.shape,
          'Duplicated:',debris_integrated.duplicated().sum()
          ,debris_integrated['SOURCE_GROUP'].value_counts())

    integrated_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/'
    )

    debris_integrated.to_parquet(
        integrated_path / 'debris_integrated.parquet',
        engine='pyarrow',
        index=False
    )

#debris_merge()

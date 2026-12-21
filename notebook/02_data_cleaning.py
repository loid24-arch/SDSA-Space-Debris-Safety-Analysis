import pandas as pd
from pathlib import Path

def clean_satcat():
    # Step 1: Define paths and load dataset
    df = pd.read_parquet(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/satcat.parquet'
    )

    new_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/'
    )
    new_path.mkdir(parents=True, exist_ok=True)

    # Step 2: Convert date columns
    df['LAUNCH_DATE'] = pd.to_datetime(df['LAUNCH_DATE'])
    df['DECAY_DATE'] = pd.to_datetime(df['DECAY_DATE'])

    # Step 3: Identify missing orbital parameters
    # Keep all records in the master catalog.
    # Create a separate dataset with complete orbital parameters.
    orbital_cols = ['INCLINATION', 'PERIOD', 'PERIGEE', 'APOGEE']

    print("Missing all four:", df[orbital_cols].isna().all(axis=1).sum())
    print("Missing any of four:", df[orbital_cols].isna().any(axis=1).sum())

    df_orbital = df.dropna(subset=orbital_cols)

    print("Orbital dataset shape:", df_orbital.shape)

    # Step 4: Validate orbital parameters
    invalid_inclination = (
        (df_orbital['INCLINATION'] < 0) |
        (df_orbital['INCLINATION'] > 180)
    ).sum()

    invalid_period = (df_orbital['PERIOD'] <= 0).sum()

    invalid_perigee = (df_orbital['PERIGEE'] < 0).sum()

    invalid_apogee = (
        df_orbital['APOGEE'] < df_orbital['PERIGEE']
    ).sum()

    print(
        'Invalid inclination:', invalid_inclination,
        'period:', invalid_period,
        'perigee:', invalid_perigee,
        'apogee:', invalid_apogee
    )

    # Step 5: Save cleaned datasets
    df.to_parquet(
        new_path / 'satcat_master.parquet',
        engine='pyarrow',
        index=False
    )

    df_orbital.to_parquet(
        new_path / 'satcat_orbital.parquet',
        engine='pyarrow',
        index=False
    )

    print("SATCAT cleaning completed successfully!")


# Run SATCAT cleaning
#clean_satcat()

def clean_current_catalog():
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')
    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/current_catalog.parquet')



    # Convert date columns
    df['epoch'] = pd.to_datetime(df['epoch'], format='mixed')
    df['snapshot_date'] = pd.to_datetime(df['snapshot_date'], format='mixed')
    df['last_seen'] = pd.to_datetime(df['last_seen'], format='mixed')
    #print(df.info())

    # Validating Orbital Values

    invalid_altitude = (df['altitude_km'] < 0).sum()
    inclination = ((df['inclination'] <0) | (df['inclination'] >180)).sum()
    eccentricity = ((df['eccentricity'] < 0) | (df['eccentricity'] >=1)).sum()
    mean_motion = (df['mean_motion'] <=0).sum()
    '''print('invalid altitude.:',invalid_altitude,
          'inclination:', inclination,
          'eccentricity:', eccentricity,
          'mean_motion:', mean_motion)'''

    #saving the file
    df.to_parquet(new_path /'current_catalog.parquet', engine='pyarrow', index=False)

    print("Catalog cleaning completed successfully!")

#clean_current_catalog()

def clean_trajectory_timeseries():
    df = pd.read_parquet("/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/trajectory_timeseries.parquet")
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')

    #Converting date columns
    df['epoch'] = pd.to_datetime(df['epoch'], format='mixed')
    df['snapshot_date'] = pd.to_datetime(df['snapshot_date'], format='mixed')
    df['last_seen'] = pd.to_datetime(df['last_seen'], format='mixed')

    duplicates = df[df.duplicated(keep=False)]

    #print(duplicates[['norad_id', 'epoch', 'snapshot_date', 'last_seen']].head(20))

    df_clean = df.drop_duplicates()

    #print("Original rows:", len(df))
    #print("Cleaned rows:", len(df_clean))
    #print("Remaining duplicates:", df_clean.duplicated().sum())

    missing = df_clean.isna().sum()
    #print(missing[missing > 0].sort_values(ascending=False))

    # Saving

    df_clean.to_parquet(new_path / 'trajectory_timeseries.parquet', engine='pyarrow', index=False)
    print("Final shape",df_clean.shape)
    print(df_clean.duplicated().sum())
#clean_trajectory_timeseries()

def Fengyun_1_C_debris():
    df = pd.read_parquet("/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/2.parquet")
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')

    #print(df.info())

    # Convert Date Column

    df['EPOCH'] = pd.to_datetime(df['EPOCH'], format='mixed')
    print(df.info())
    invalid_inclination = (
            (df['INCLINATION'] < 0) |
            (df['INCLINATION'] > 180)
    ).sum()

    invalid_eccentricity = (
            (df['ECCENTRICITY'] < 0) |
            (df['ECCENTRICITY'] >= 1)
    ).sum()

    invalid_mean_motion = (df['MEAN_MOTION'] <= 0).sum()

    print(invalid_inclination, invalid_eccentricity, invalid_mean_motion)

    # Saving file
    #df.to_parquet(new_path/'Fengyun_C_debris.parquet', engine='pyarrow', index=False)
    print("Cleaning done")

#Fengyun_1_C_debris()

def Iridium_33_debris():
    df = pd.read_parquet("/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/3.parquet")
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')

    print(df.info())
    print(df.isna().sum())
    print(df.isnull().sum())
    print(df.duplicated().sum())
    invalid_inclination = (
            (df['INCLINATION'] < 0) |
            (df['INCLINATION'] > 180)
    ).sum()

    invalid_eccentricity = (
            (df['ECCENTRICITY'] < 0) |
            (df['ECCENTRICITY'] >= 1)
    ).sum()

    invalid_mean_motion = (df['MEAN_MOTION'] <= 0).sum()

    print(invalid_inclination, invalid_eccentricity, invalid_mean_motion)

    df.to_parquet(new_path / 'Iridium_33_debris.parquet', engine='pyarrow', index=False)
    print("Cleaning done")

#Iridium_33_debris()

def unknown_file():
    df = pd.read_parquet("/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/csvvvvv.parquet")
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')

    print(df.columns)
    invalid_inclination = (
            (df['INCLINATION'] < 0) |
            (df['INCLINATION'] > 180)
    ).sum()

    invalid_eccentricity = (
            (df['ECCENTRICITY'] < 0) |
            (df['ECCENTRICITY'] >= 1)
    ).sum()

    invalid_mean_motion = (df['MEAN_MOTION'] <= 0).sum()

    df.to_parquet(new_path / 'unknown.parquet', engine='pyarrow', index=False)
    print("Cleaning done")

#unknown_file()

def sort_min_Range():
    df = pd.read_parquet("/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/sort-minRange.parquet")
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')

    # Date time Convertion

    df['TCA'] = pd.to_datetime(df['TCA'])

    invalid_tca_range = (df['TCA_RANGE'] < 0).sum()
    invalid_tca_relative_speed = (df['TCA_RELATIVE_SPEED'] < 0).sum()
    invalid_max_prob = ((df['MAX_PROB'] < 0)| (df['MAX_PROB'] > 1)).sum()

    #print(invalid_tca_range, invalid_tca_relative_speed, invalid_max_prob)

    df.to_parquet(new_path / 'Sort_min.parquet', engine='pyarrow', index=False)
    print("Cleaning done")

#sort_min_Range()

def cosmos_2251_debris():
    df = pd.read_parquet("/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/cosmos_2251_debris.parquet")
    new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/')

    invalid_inclination = (
            (df['INCLINATION'] < 0) |
            (df['INCLINATION'] > 180)
    ).sum()

    invalid_eccentricity = (
            (df['ECCENTRICITY'] < 0) |
            (df['ECCENTRICITY'] >= 1)
    ).sum()

    invalid_mean_motion = (df['MEAN_MOTION'] <= 0).sum()

    #print(invalid_inclination, invalid_eccentricity, invalid_mean_motion)

    df.to_parquet(new_path / 'Cosmos_2251_debris.parquet', engine='pyarrow', index=False)
    print("Cleaning done")

cosmos_2251_debris()

def st_nit():
        ingested_path = Path(
            '/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/'
        )
        new_path = Path(
            '/Users/nitisharathod/PycharmProjects/SDSA/data/cleaned_ingested_file/'
        )
        new_path.mkdir(parents=True, exist_ok=True)

        # Find the Space-Track dataset
        files = list(ingested_path.glob('st_*.parquet'))

        if len(files) != 1:
            raise FileNotFoundError(
                f"Expected one Space-Track file, found {len(files)}"
            )

        df = pd.read_parquet(files[0])

        print("Original shape:", df.shape)

        # Step 2: Convert dates
        df['CREATED'] = pd.to_datetime(
            df['CREATED'], format='mixed'
        )
        df['TCA'] = pd.to_datetime(
            df['TCA'], format='mixed'
        )

        # Step 3: Check duplicates
        duplicates = df.duplicated().sum()
        print("Duplicate rows:", duplicates)

        # Remove exact duplicate rows, if any
        df_clean = df.drop_duplicates().copy()

        # Step 4: Check missing values
        print("\nMissing values:")
        print(df_clean.isna().sum()[df_clean.isna().sum() > 0])

        # Keep missing PC and RCS values unchanged

        # Step 5: Validate collision-related parameters
        invalid_min_range = (df_clean['MIN_RNG'] < 0).sum()

        invalid_pc = (
                (df_clean['PC'] < 0) |
                (df_clean['PC'] > 1)
        ).sum()

        invalid_sat1_excl_vol = (
                df_clean['SAT_1_EXCL_VOL'] < 0
        ).sum()

        invalid_sat2_excl_vol = (
                df_clean['SAT_2_EXCL_VOL'] < 0
        ).sum()

        invalid_ids = (
                (df_clean['SAT_1_ID'] <= 0) |
                (df_clean['SAT_2_ID'] <= 0)
        ).sum()

        print("\nValidation results:")
        print("Invalid minimum range:", invalid_min_range)
        print("Invalid collision probability:", invalid_pc)
        print("Invalid satellite 1 exclusion volume:", invalid_sat1_excl_vol)
        print("Invalid satellite 2 exclusion volume:", invalid_sat2_excl_vol)
        print("Invalid satellite IDs:", invalid_ids)

        # Step 6: Check for invalid records before saving
        total_invalid = (
                invalid_min_range +
                invalid_pc +
                invalid_sat1_excl_vol +
                invalid_sat2_excl_vol +
                invalid_ids
        )

        if total_invalid > 0:
            print("Validation failed. Review invalid records before saving.")
            return

        # Step 7: Save cleaned dataset
        df_clean.to_parquet(
            new_path / 'spacetrack_cdm_cleaned.parquet',
            engine='pyarrow',
            index=False
        )

        print("\nFinal shape:", df_clean.shape)
        print("Space-Track CDM cleaning completed!")

st_nit()
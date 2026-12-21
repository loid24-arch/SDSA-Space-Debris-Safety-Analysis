import pandas as pd
from pathlib import Path


def orbital_hotspot_analysis():

    # Step 1: Define paths
    base_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/'
    )

    cleaned_path = base_path / 'cleaned_ingested_file'
    feature_path = base_path / 'features'

    feature_path.mkdir(parents=True, exist_ok=True)

    # Step 2: Load orbital catalog
    df = pd.read_parquet(
        cleaned_path / 'satcat_orbital.parquet'
    )

    print("Original dataset shape:", df.shape)

    # Step 3: Calculate orbital altitude proxy
    df['ALTITUDE_PROXY_KM'] = (
        df['PERIGEE'] + df['APOGEE']
    ) / 2

    # Step 4: Create 100 km altitude bands (200–2000 km)
    bins = list(range(200, 2100, 100))

    df['LEO_ALTITUDE_BAND'] = pd.cut(
        df['ALTITUDE_PROXY_KM'],
        bins=bins,
        right=False
    )

    # Step 5: Identify debris objects
    df['IS_DEBRIS'] = df['OBJECT_TYPE'].eq('DEB')

    # Step 6: Calculate object congestion
    congestion = df.groupby(
        'LEO_ALTITUDE_BAND',
        observed=True
    ).size()

    # Step 7: Calculate debris concentration
    debris_congestion = df.groupby(
        'LEO_ALTITUDE_BAND',
        observed=True
    )['IS_DEBRIS'].sum()

    # Step 8: Calculate debris percentage
    debris_percentage = (
        debris_congestion / congestion
    ) * 100

    # Step 9: Create hotspot summary
    orbital_hotspots = pd.DataFrame({
        'TOTAL_OBJECTS': congestion,
        'DEBRIS_OBJECTS': debris_congestion,
        'DEBRIS_PERCENTAGE': debris_percentage
    }).reset_index()

    orbital_hotspots = orbital_hotspots.sort_values(
        'TOTAL_OBJECTS',
        ascending=False
    )
    df['LEO_ALTITUDE_BAND'] = (
        df['LEO_ALTITUDE_BAND'].astype('string')
    )

    orbital_hotspots['LEO_ALTITUDE_BAND'] = (
        orbital_hotspots['LEO_ALTITUDE_BAND'].astype('string')
    )
    # Step 10: Display results
    print("\nTop 5 most congested altitude bands:")
    print(orbital_hotspots.head(5))

    print("\nTop 5 highest debris percentages:")
    print(
        orbital_hotspots.sort_values(
            'DEBRIS_PERCENTAGE',
            ascending=False
        ).head(5)
    )

    print("\nObjects outside selected LEO bands:",
          df['LEO_ALTITUDE_BAND'].isna().sum())

    # Step 11: Save feature-engineered datasets
    df.to_parquet(
        feature_path / 'satellite_orbital_features.parquet',
        engine='pyarrow',
        index=False
    )

    orbital_hotspots.to_parquet(
        feature_path / 'orbital_hotspots.parquet',
        engine='pyarrow',
        index=False
    )

    print("\nOrbital hotspot feature engineering completed!")


#orbital_hotspot_analysis()

def Conjuction_risk_analysis():

    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/conjunction_integrated.parquet')

    #print(df.info())
    count_1 = df['NORAD_CAT_ID_1'].value_counts()
    count_2 = df['NORAD_CAT_ID_2'].value_counts()

    total_encounter = count_1.add(count_2,fill_value=0)
    #print(total_encounter.sort_values(ascending=False).head(10))

    min1 = df.groupby('NORAD_CAT_ID_1')['TCA_RANGE'].min()
    min2 = df.groupby('NORAD_CAT_ID_2')['TCA_RANGE'].min()
    max1 = df.groupby('NORAD_CAT_ID_1')['MAX_PROB'].max()
    max2 = df.groupby('NORAD_CAT_ID_2')['MAX_PROB'].max()

    max_prob= pd.concat([max1, max2], axis=1).max(axis=1)
    min_dis= pd.concat([min1,min2], axis=1).min(axis=1)
    #print(min_dis.sort_values(ascending=False).head(10))
    #print(max_prob.sort_values(ascending=False).head(10))




    speed_1 = df.groupby('NORAD_CAT_ID_1')['TCA_RELATIVE_SPEED'].sum()
    speed_2 = df.groupby('NORAD_CAT_ID_2')['TCA_RELATIVE_SPEED'].sum()

    total_speed = speed_1.add(speed_2,fill_value=0)

    average_relative_speed = total_speed / total_encounter

    conjunction_features = pd.DataFrame({
        'ENCOUNTER_COUNT':total_encounter,
        'MIN_DISTANCE': min_dis,
        'MAX_DISTANCE': max_prob,
        'AVERAGE_SPEED': average_relative_speed,
    })

    conjunction_features.index.name = 'NORAD_ID'
    conjunction_features = conjunction_features.reset_index()

    print(conjunction_features.head())
    print(conjunction_features.shape)

    feature_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/features')

    conjunction_features.to_parquet(
        feature_path / 'conjunction_features.parquet',
        engine='pyarrow',
        index=False
    )

#Conjuction_risk_analysis()

def orbital_trajectory_change():
    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/integrated/orbital_history_integrated.parquet')

    #print(df.info())

    df=df.sort_values(by=['norad_id','epoch'])

    df['ALTITUDE_CHANGE_KM'] = df.groupby('norad_id')['altitude_km'].diff()


    df['INCLINATION_CHANGE'] = df.groupby('norad_id')['inclination'].diff()

    print(df[['norad_id','ALTITUDE_CHANGE_KM','epoch','INCLINATION_CHANGE']].head(10))

    feature_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/features/'
    )

    feature_path.mkdir(parents=True, exist_ok=True)

    df.to_parquet(
        feature_path / 'orbital_trajectory_features.parquet',
        engine='pyarrow',
        index=False
    )


#orbital_trajectory_change()

def satellite_protection_priority():

    base_path = Path(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/'
    )

    feature_path = base_path / 'features'

    # Step 1: Load existing features
    satellites = pd.read_parquet(
        feature_path / 'satellite_orbital_features.parquet'
    )

    conjunctions = pd.read_parquet(
        feature_path / 'conjunction_features.parquet'
    )

    # Step 2: Keep payloads (satellites)
    satellites = satellites[
        satellites['OBJECT_TYPE'] == 'PAY'
    ].copy()

    # Step 3: Connect conjunction indicators
    df = pd.merge(
        satellites,
        conjunctions,
        left_on='NORAD_CAT_ID',
        right_on='NORAD_ID',
        how='left',
        validate='one_to_one'
    )
    df = df.rename(columns={
        'MIN_DISTANCE': 'MIN_DISTANCE_KM'
    })
    print("Conjunction columns:", conjunctions.columns.tolist())
    print("Merged columns:", df.columns.tolist())

    # Step 4: Calculate relative thresholds
    # Based only on payloads with conjunction records
    frequency_limit = df['ENCOUNTER_COUNT'].quantile(0.75)

    distance_limit = df['MIN_DISTANCE_KM'].quantile(0.25)

    # Step 5: Identify priority conditions
    frequent = df['ENCOUNTER_COUNT'] >= frequency_limit

    close = df['MIN_DISTANCE_KM'] <= distance_limit

    # Step 6: Assign monitoring priorities
    df['PROTECTION_PRIORITY'] = 'Routine review'

    df.loc[
        frequent | close,
        'PROTECTION_PRIORITY'
    ] = 'Elevated review'

    df.loc[
        frequent & close,
        'PROTECTION_PRIORITY'
    ] = 'Priority review'

    # Objects without conjunction data are not zero-risk
    df.loc[
        df['ENCOUNTER_COUNT'].isna(),
        'PROTECTION_PRIORITY'
    ] = 'No conjunction data'

    # Step 7: Display results
    print("Total payloads:", len(df))

    print("\nProtection priority distribution:")
    print(df['PROTECTION_PRIORITY'].value_counts())

    print("\nPriority review satellites:")
    print(
        df[df['PROTECTION_PRIORITY'] == 'Priority review'][
            [
                'NORAD_CAT_ID',
                'OBJECT_NAME',
                'ENCOUNTER_COUNT',
                'MIN_DISTANCE_KM',
                'MAX_DISTANCE',
                'PROTECTION_PRIORITY'
            ]
        ].sort_values(
            'ENCOUNTER_COUNT',
            ascending=False
        ).head(10)
    )

    # Step 8: Save results
    df.to_parquet(
        feature_path / 'satellite_protection_priority.parquet',
        engine='pyarrow',
        index=False
    )

    print("\nSatellite protection features saved!")


satellite_protection_priority()
import pandas as pd
from pathlib import Path



def orbital_hotspots():
    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/features/orbital_hotspots.parquet')
    parent_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/Dashboard/')
    file_path = Path('/Users/nitisharathod/Desktop/')
    parent_path.mkdir(parents=True, exist_ok=True)

    df.to_csv(parent_path / 'orbital_hotspots.csv', index=False)
    df.to_csv(file_path / 'orbital_hotspots.csv', index=False)
    print("CSV exported successfully!")
#orbita_hotspot()

def conjunction_feature():
    df = pd.read_parquet('/Users/nitisharathod/PycharmProjects/SDSA/data/features/conjunction_features.parquet')
    parent_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/Dashboard/')
    file_path = Path('/Users/nitisharathod/Desktop/')
    parent_path.mkdir(parents=True, exist_ok=True)

    df.to_csv(parent_path / 'conjunction_feature.csv', index=False)
    df.to_csv(file_path / 'conjunction_feature.csv', index=False)
    print("CSV exported successfully!")
#conjunction_feature()

def SAT_PROTECTION_PRIO():
    df = pd.read_parquet(
        '/Users/nitisharathod/PycharmProjects/SDSA/data/features/satellite_protection_priority.parquet'
    )
    parent_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/Dashboard/')
    file_path = Path('/Users/nitisharathod/Desktop/')

    df = df.groupby('PROTECTION_PRIORITY').agg(
        TOTAL_SATELLITES=('PROTECTION_PRIORITY', 'size'),
        AVG_ENCOUNTERS=('ENCOUNTER_COUNT', 'mean'),
        AVG_MIN_DISTANCE=('MIN_DISTANCE_KM', 'mean')
    ).reset_index()
    df.to_csv(parent_path / 'sat_pro_prio.csv', index=False)
    df.to_csv(file_path / 'sat_pro_prio.csv', index=False)
    print("CSV exported successfully!")
    print(df)
#SAT_PROTECTION_PRIO()

def the_big_one():
    # Paths
    base_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data')

    input_path = base_path / 'features/orbital_trajectory_features.parquet'
    output_path = base_path / 'Dashboard'

    output_path.mkdir(parents=True, exist_ok=True)

    # Read only the required columns
    df = pd.read_parquet(
        input_path,
        columns=['norad_id', 'epoch', 'altitude_km', 'ALTITUDE_CHANGE_KM']
    )

    # Calculate absolute altitude change
    df['ABS_ALTITUDE_CHANGE'] = df['ALTITUDE_CHANGE_KM'].abs()

    # Find maximum change for each object
    summary = (
        df.groupby('norad_id')['ABS_ALTITUDE_CHANGE']
        .max()
        .reset_index()
    )

    summary = summary.rename(
        columns={'ABS_ALTITUDE_CHANGE': 'MAX_ALTITUDE_CHANGE_KM'}
    )

    # Top 20 objects
    top20 = summary.nlargest(20, 'MAX_ALTITUDE_CHANGE_KM')

    # Export summary
    top20.to_csv(
        output_path / 'top20_altitude_changes.csv',
        index=False
    )

    # Extract historical observations for these objects
    history = df[df['norad_id'].isin(top20['norad_id'])].copy()

    history = history.sort_values(['norad_id', 'epoch'])

    # Export time series
    history[
        ['norad_id', 'epoch', 'altitude_km']
    ].to_csv(
        output_path / 'top20_orbital_history.csv',
        index=False
    )

    print("Top 20 summary:", top20.shape)
    print("Historical records:", history.shape)
    print("Dashboard CSV files exported successfully!")
the_big_one()
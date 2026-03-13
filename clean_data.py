import pandas as pd

input_path = r'C:\Users\yasin\Desktop\Portafolio\04_migration_research_analysis\data_raw\eurostat_asylum_applications.csv.gz'
output_path = r'C:\Users\yasin\Desktop\Portafolio\04_migration_research_analysis\data_processed\asylum_clean.csv'

df = pd.read_csv(input_path, compression='gzip')

df = df[['geo', 'TIME_PERIOD', 'OBS_VALUE']].copy()
df = df[df['geo'] != 'European Union - 27 countries (from 2020)']
df = df.rename(columns={
    'geo': 'country',
    'TIME_PERIOD': 'period',
    'OBS_VALUE': 'applications'
})

df = df.sort_values(['country', 'period']).reset_index(drop=True)

df.to_csv(output_path, index=False)

print(df.head())
print()
print(df.shape)
print()
print(f'Archivo guardado en: {output_path}')

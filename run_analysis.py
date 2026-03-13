import os
import pandas as pd
import matplotlib.pyplot as plt

input_path = r'C:\Users\yasin\Desktop\Portafolio\04_migration_research_analysis\data_processed\asylum_clean.csv'
output_dir = r'C:\Users\yasin\Desktop\Portafolio\04_migration_research_analysis\docs\figures'

os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_path)
df['period'] = pd.to_datetime(df['period'])

# 1. Evolución total mensual
monthly_total = df.groupby('period', as_index=False)['applications'].sum()

plt.figure(figsize=(10, 5))
plt.plot(monthly_total['period'], monthly_total['applications'])
plt.title('Monthly asylum applications in Europe')
plt.xlabel('Period')
plt.ylabel('Applications')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '01_monthly_total.png'))
plt.close()

# 2. Top 10 países por total acumulado
top_countries = (
    df.groupby('country', as_index=False)['applications']
    .sum()
    .sort_values('applications', ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
plt.bar(top_countries['country'], top_countries['applications'])
plt.xticks(rotation=45, ha='right')
plt.title('Top 10 countries by asylum applications')
plt.xlabel('Country')
plt.ylabel('Applications')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '02_top_countries.png'))
plt.close()

# 3. Comparación entre países seleccionados
selected = ['Germany', 'France', 'Spain', 'Italy']
df_selected = df[df['country'].isin(selected)]

plt.figure(figsize=(10, 5))
for country in selected:
    country_data = df_selected[df_selected['country'] == country]
    plt.plot(country_data['period'], country_data['applications'], label=country)

plt.title('Monthly asylum applications in selected countries')
plt.xlabel('Period')
plt.ylabel('Applications')
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '03_selected_countries.png'))
plt.close()

print(f'Gráficos guardados en: {output_dir}')
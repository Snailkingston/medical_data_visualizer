import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load data
def load_data(filepath):
    df = pd.read_csv(filepath)
    return df

# 2. Add overweight column
def add_overweight(df):
    df['BMI'] = df['weight'] / ((df['height']/100) ** 2)
    df['overweight'] = (df['BMI'] > 25).astype(int)
    return df

# 3. Normalize cholesterol and glucose
def normalize(df):
    df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
    df['gluc'] = (df['gluc'] > 1).astype(int)
    return df

# 4. Clean data for heatmap
def clean_data(df):
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]
    return df_heat

# 5. Categorical plot
def draw_cat_plot(df):
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
    )
    cat_plot = sns.catplot(x='variable', hue='value', col='cardio', data=df_cat, kind='count')
    return cat_plot.fig

# 6. Heatmap
def draw_heat_map(df):
    df_heat = clean_data(df)
    corr = df_heat.corr()
    mask = np.triu(corr)
    fig, ax = plt.subplots(figsize=(12,10))
    sns.heatmap(corr, annot=True, fmt=".1f", mask=mask, cmap='coolwarm', ax=ax)
    return fig

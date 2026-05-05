def fetch_medal_tally(df, year, country):
    temp_df = df.copy()

    if year != 'Overall':
        temp_df = temp_df[temp_df['Year'] == year]

    if country != 'Overall':
        temp_df = temp_df[temp_df['region'] == country]

    medal_tally = temp_df.groupby('region')['Medal'].count().reset_index()
    medal_tally = medal_tally.sort_values(by='Medal', ascending=False)

    return medal_tally


def overall_stats(df):
    editions = df['Year'].nunique()
    countries = df['region'].nunique()
    events = df['Event'].nunique()
    athletes = df['Name'].nunique()
    return editions, countries, events, athletes


def nations_over_time(df):
    nations = df.groupby('Year')['region'].nunique().reset_index()
    nations.rename(columns={'region': 'No of Countries'}, inplace=True)
    return nations


def age_distribution(df):
    return df[df['Age'].notna()]


def men_vs_women(df):
    return df.groupby(['Year', 'Sex']).size().reset_index(name='Count')


def country_yearly_medal(df, country):
    temp_df = df[df['region'] == country]
    result = temp_df.groupby('Year')['Medal'].count().reset_index()
    return result


def top_athletes(df):
    x = df['Name'].value_counts().reset_index().head(10)
    x.columns = ['Name', 'Medals']
    return x


def heatmap_data(df):
    heatmap_df = df.pivot_table(index='Sport', columns='Year', values='Medal', aggfunc='count').fillna(0)
    return heatmap_df
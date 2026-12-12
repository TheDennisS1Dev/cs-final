import load_data as ld
import numpy as np
import matplotlib.pyplot as plt

data = ld.load_rows()

def count_of_rows(dataset):
    if dataset is None:
        return 0
    
    return len(dataset)

def avg_of_column(column, dataset):
    if (dataset is None) or (column == ""):
        return 0

    return sum(row[column] for row in dataset) / count_of_rows(dataset)

def most_popular(column, region, dataset):
    if (dataset is None) or (column == "") or (region == ""):
        return 0

    mosts = {}
    for row in dataset:
        if row[column] in mosts:
            mosts[row[column]] += row[region]
        else:
            mosts.update({row[column]: row[region]}) 

    return max(mosts.items(), key=lambda elm: elm[1])[0]

def year_stats(column, region, dataset):
    if (dataset is None) or (column == "") or (region == ""):
        return {}

    years = {}
    for row in dataset:
        if row['year'] in years:
            if row[column] in years[row['year']]:
                years[row['year']][row[column]] += row[region]
            else:
                years[row['year']].update({row[column]: row[region]})
        else:
            years.update({row['year']: {row[column]: row[region]}})

    return dict(sorted(years.items()))

def yearly_leaders(dataset):
    if dataset is None:
        return {}

    years = {}
    for year in dataset:
        years.update({year: max(dataset[year].items(), key=lambda elm: elm[1])[0]})

    return years

def sum_info(value, dataset):
    if dataset is None or value == "":
        return 0.0

    return sum([row.get(value, 0.0) for row in dataset.values()])

def avg_percent_per_game(value_first, value_second, dataset):
    if not dataset or not value_first or not value_second:
        return 0.0
    
    shares = [(row[value_first] / row[value_second]) * 100 for row in dataset if row[value_second] > 0]
    return sum(shares) / len(shares)

def sum_per_years(dataset):
    if dataset is None:
        return {}

    years = {}
    for year in dataset:
        years.update({year: sum(dataset[year].values())})
    return years

def column_stats(column, sales, dataset):
    if not column or not dataset:
        return {}

    work_dict = {}
    for row in dataset:
        if row[column] not in work_dict:
            work_dict.update({row[column]: row[sales]})
        else:
            work_dict[row[column]] += row[sales]

    return work_dict

years_genres_na = year_stats('genre', 'na_sales', data)
years_genres_eu = year_stats('genre', 'eu_sales', data)
years_platforms_na = year_stats('platform', 'na_sales', data)
years_platforms_eu = year_stats('platform', 'eu_sales', data)

values = np.array([row["global_sales"] for row in data], dtype=float)
above_average = values[values > values.mean()]
table = np.array([[row["na_sales"], row["eu_sales"]] for row in data], dtype=float)

lines = [
    f"Сколько строк прочитано из файла: {count_of_rows(data)}",
    f"\nСреднее значение продаж игр в Северной Америке (столбец NA_Sales): {avg_of_column('na_sales', data):.4f} млн копий",
    f"Среднее значение продаж игр в Европе (столбец EU_Sales): {avg_of_column('eu_sales', data):.4f} млн копий",
    f"\nСамый популярный жанр игр в Северной Америке: {most_popular('genre', 'na_sales', data)}",
    f"Самый популярный жанр игр в Европе: {most_popular('genre', 'eu_sales', data)}",
    f"\nСамая популярная платформа для игр в Северной Америке: {most_popular('platform', 'na_sales', data)}",
    f"Самая популярная платформа для игр в Европе: {most_popular('platform', 'eu_sales', data)}",
    "\nЖанры-лидеры в Северной Америке:",
    *[f"Год {year}: {genre}" for year, genre in yearly_leaders(years_genres_na).items()],
    "\nЖанры-лидеры в Европе:",
    *[f"Год {year}: {genre}" for year, genre in yearly_leaders(years_genres_eu).items()],
    "\nПлатформы-лидеры в Северной Америке:",
    *[f"Год {year}: {platform}" for year, platform in yearly_leaders(years_platforms_na).items()],
    "\nПлатформы-лидеры в Европе:",
    *[f"Год {year}: {platform}" for year, platform in yearly_leaders(years_platforms_eu).items()],
    "\nСравнение продаж игр для ПК и PS4 в Северной Америке за весь период времени",
    f"PC: {sum_info('PC', years_platforms_na):.4f} млн копий VS PS4: {sum_info('PS4', years_platforms_na):.4f} млн копий",
    "Сравнение продаж игр для ПК и PS4 в Европе за весь период времени",
    f"PC: {sum_info('PC', years_platforms_eu):.4f} млн копий VS PS4: {sum_info('PS4', years_platforms_eu):.4f} млн копий",
    f"\nСредняя доля продаж одной игры в Северной Америке от мировых: {avg_percent_per_game('na_sales', 'global_sales', data):.4f}%",
    f"Средняя доля продаж одной игры в Европе от мировых: {avg_percent_per_game('eu_sales', 'global_sales', data):.4f}%",
    f"\nФорма массива values: {values.shape}",
    f"Среднее и максимум: {values.mean():.4f} и {values.max():.4f} млн копий",
    f"Игр с продажами выше среднего: {len(above_average)}",
    f"Форма таблицы table: {table.shape}",
    "Первые 3 строки и 2 столбца:",
    str(table[:3, :2])
]

report_text = "\n".join(lines)
print(report_text)

ld.RESULT_DIR.mkdir(parents=True, exist_ok=True)
with open(ld.RESULT_DIR / "answers.txt", mode="w", encoding="utf-8") as file:
    file.write(report_text + "\n")

ld.CHARTS_DIR.mkdir(parents=True, exist_ok=True)
eu_sales = sum_per_years(years_platforms_eu)
na_sales = sum_per_years(years_platforms_na)
fig, ax = plt.subplots(figsize=(11, 6))
ax.plot(list(na_sales.keys()), list(na_sales.values()), marker="o", label="Северная Америка (NA)")
ax.plot(list(eu_sales.keys()), list(eu_sales.values()), marker="s", label="Европа (EU)")
ax.set_title("Продажи видеоигр по годам: Северная Америка и Европа")
ax.set_xlabel("Год релиза")
ax.set_ylabel("Продажи, млн копий")
ax.grid(True, alpha=0.3)
ax.legend()
fig.savefig(ld.CHARTS_DIR / "sales_by_year.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 6))
na_genres_sales = dict(sorted(column_stats('genre', 'na_sales', data).items(), key=lambda elem: elem[1]))
ax.bar(list(na_genres_sales.keys()), list(na_genres_sales.values()))
ax.set_ylim(bottom=0)
plt.setp(ax.get_xticklabels(), rotation=35, ha="right")
ax.set_title("Продажи видеоигр по жанрам в Северной Америке\nза весь период")
ax.set_xlabel("Жанр")
ax.set_ylabel("Продажи, млн копий")
fig.savefig(ld.CHARTS_DIR / "sales_by_genre.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 6))
na_sales_filtered = [row["na_sales"] for row in data if row["na_sales"] <= 2.0]
ax.hist(na_sales_filtered, bins=25)
ax.set_title("Распределение продаж одной игры в Северной Америке (до 2 млн копий)")
ax.set_xlabel("Продажи, млн копий")
ax.set_ylabel("Количество игр")
fig.savefig(ld.CHARTS_DIR / "na_sales_hist.png")
plt.close(fig)

na_all = [row["na_sales"] for row in data]
eu_all = [row["eu_sales"] for row in data]

fig, ax = plt.subplots(figsize=(11, 6))
ax.scatter(na_all, eu_all, alpha=0.4)
ax.set_title("Связь продаж игр в Северной Америке и Европе")
ax.set_xlabel("Продажи в Северной Америке, млн копий")
ax.set_ylabel("Продажи в Европе, млн копий")
ax.grid(True, alpha=0.3)
fig.savefig(ld.CHARTS_DIR / "na_vs_eu_scatter.png")
plt.close(fig)
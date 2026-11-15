from pathlib import Path

import numpy as np
import pandas as pd


FOLDER = Path(__file__).resolve().parent
FILE = FOLDER / "tested.csv"
PROCESSED = FOLDER / "titanic_processed.csv"
STATISTICS = FOLDER / "titanic_statistics.csv"

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)


def title(text):
    print()
    print("=" * 70)
    print(text)
    print("=" * 70)


title("Часть II. Загрузка и первичный анализ данных")
try:
    df = pd.read_csv(FILE)
except FileNotFoundError:
    print(f"Файл {FILE.name} не найден. Скачай CSV по ссылке из answers.md и положи рядом со скриптом.")
    raise SystemExit(1)

required = ["Age", "Sex", "Pclass", "Fare", "Embarked", "Cabin", "Survived"]
absent = [name for name in required if name not in df.columns]
if absent:
    print("В файле нет столбцов:", ", ".join(absent))
    print("Нужен CSV с колонкой Survived. Ссылка на исходный файл есть в answers.md.")
    raise SystemExit(1)

print("[6] Файл загружен:", FILE.name)

try:
    n = int(input("[7] Сколько первых строк вывести: "))
except ValueError:
    n = 5
    print("Нужно число, беру 5")
print(df.head(n))

print("\n[8] Последние 5 строк:")
print(df.tail(5))

print("\n[9] Строк и столбцов:", df.shape[0], "и", df.shape[1])

print("\n[10] Названия столбцов:")
print(list(df.columns))

print("\n[11] Типы данных:")
print(df.dtypes)

numeric = [name for name in ["Age", "SibSp", "Parch", "Fare"] if name in df.columns]
categorical = [name for name in df.columns if name not in numeric and name != "PassengerId"]
print("\n[12] Числовые признаки:", numeric)
print("     Категориальные признаки:", categorical)
print("     PassengerId — просто идентификатор, в анализе не участвует")

print("\n[13] Статистика числовых признаков:")
print(df[numeric].agg(["mean", "median", "min", "max", "std"]).round(2))

print("\n[14] Пассажиров по классам:")
print(df["Pclass"].value_counts().sort_index())

print("\n[15] Уникальных значений в Embarked:", df["Embarked"].nunique())
print("     Это:", list(df["Embarked"].dropna().unique()))


title("Часть III. Обработка пропущенных значений")
shape_before = df.shape

missing = df.isna().sum()
print("[16] Пропусков в каждом столбце:")
print(missing)

percent = (missing / len(df) * 100).round(2)
print("\n[17] Процент пропусков:")
print(percent)

worst = missing.idxmax()
print(f"\n[18] Больше всего пропусков в столбце {worst}: {missing[worst]} ({percent[worst]}%)")


def age_stats(series):
    return [series.mean(), series.median(), series.min(), series.max(), series.std(), series.count()]


rows = [
    "Среднее арифметическое",
    "Медиана",
    "Минимальный возраст",
    "Максимальный возраст",
    "Стандартное отклонение",
    "Количество известных значений",
]

before = age_stats(df["Age"])
print("\n[19] Age до заполнения:")
for name, value in zip(rows, before):
    print(f"     {name}: {value:.2f}")

age_original = df["Age"].copy()
median_known = df["Age"].median()
df["Age"] = df["Age"].fillna(median_known)
print(f"\n[20] Пропуски в Age заполнены медианой известных возрастов: {median_known}")

after = age_stats(df["Age"])
print("\n[21] Age после заполнения:")
for name, value in zip(rows, after):
    print(f"     {name}: {value:.2f}")

compare = pd.DataFrame({"До обработки": before, "После обработки": after}, index=rows)
print("\n[22] Сравнение «до / после»:")
print(compare.round(2))

rows_before_drop = len(df)
df = df.dropna(subset=["Embarked"])
print(f"\n[23] Удалено строк без Embarked: {rows_before_drop - len(df)}")

cabin_share = df["Cabin"].isna().mean() * 100
print(f"\n[24] Доля пропусков в Cabin: {cabin_share:.2f}%")
if cabin_share > 50:
    df = df.drop(columns="Cabin")
    print("     Больше 50% — столбец Cabin удалён")
else:
    print("     Не больше 50% — столбец Cabin оставлен")

left = df.isna().sum()
left = left[left > 0]
print("\n[25] Оставшиеся пропуски:")
if left.empty:
    print("     Пропусков не осталось")
else:
    print(left)

shape_after = df.shape
print("\n[26] Размер до обработки:", shape_before, " после:", shape_after)

age_known = age_original.loc[df.index]
work = df.assign(AgeKnown=age_known)


title("Часть IV. Анализ данных с помощью NumPy")
print("Возраст в этой и следующих частях берётся только из известных значений (без заполненных")
print("медианой), чтобы выдуманные возрасты не искажали средние и фильтры.")
print("Доли по Survived описывают метки исходного CSV.")

sex = work["Sex"].to_numpy()
survived = work["Survived"].to_numpy()
age = work["AgeKnown"].to_numpy(dtype=float)
fare = work["Fare"].to_numpy(dtype=float)

male = sex == "male"
female = sex == "female"
everyone = np.ones(len(sex), dtype=bool)


def mean_age(mask):
    values = age[mask & ~np.isnan(age)]
    return values.mean() if values.size else np.nan


def show_age(value):
    return f"{value:.2f}" if not np.isnan(value) else "нет данных"


print(f"\n[31] Общий процент выживших: {np.mean(survived) * 100:.2f}%")
print(f"[32] Выжили мужчины: {np.mean(survived[male]) * 100:.2f}%, женщины: {np.mean(survived[female]) * 100:.2f}%")
print(f"[33] Средний возраст мужчин: {show_age(mean_age(male))}, женщин: {show_age(mean_age(female))}")
print("[34] Средний возраст выживших и погибших:")
for label, mask in [("мужчины", male), ("женщины", female)]:
    mean_survived = show_age(mean_age(mask & (survived == 1)))
    mean_died = show_age(mean_age(mask & (survived == 0)))
    print(f"     {label}: выжившие {mean_survived}, погибшие {mean_died}")
print(f"[35] Билет: min {np.nanmin(fare):.2f}, max {np.nanmax(fare):.2f}, средняя {np.nanmean(fare):.2f}")
print(f"[36] Стандартное отклонение возраста: {np.nanstd(age, ddof=1):.2f}")

groups = {"Мужчины": male, "Женщины": female, "Все": everyone}
compare_sex = pd.DataFrame(
    index=["Доля выживших, %", "Средний возраст", "Средний возраст выживших", "Средний возраст погибших", "Средняя цена билета"],
    columns=list(groups),
    dtype=float,
)
for name, mask in groups.items():
    compare_sex.loc["Доля выживших, %", name] = np.mean(survived[mask]) * 100
    compare_sex.loc["Средний возраст", name] = mean_age(mask)
    compare_sex.loc["Средний возраст выживших", name] = mean_age(mask & (survived == 1))
    compare_sex.loc["Средний возраст погибших", name] = mean_age(mask & (survived == 0))
    compare_sex.loc["Средняя цена билета", name] = np.nanmean(fare[mask])
print("\nСравнительная таблица:")
print(compare_sex.round(2))


title("Часть V. Фильтрация данных")
task1 = work[(work["Sex"] == "male") & (work["AgeKnown"] > 30) & (work["Pclass"] == 1)]
print("Задание 1. Мужчины старше 30, первый класс. Пассажиров:", len(task1))
print(task1.head(10))

task2 = work[((work["AgeKnown"] < 18) | (work["Sex"] == "female")) & (work["Survived"] == 1)]
print("\nЗадание 2. (моложе 18 или женщина) и выжил. Пассажиров:", len(task2))
other = work[(work["AgeKnown"] < 18) | ((work["Sex"] == "female") & (work["Survived"] == 1))]
print("          Если читать «моложе 18 (любые) или выжившие женщины»:", len(other))

mean_fare_3 = work.loc[work["Pclass"] == 3, "Fare"].mean()
task3 = work[(work["Pclass"] == 3) & (work["Fare"] > mean_fare_3)]
print(f"\nЗадание 3. Третий класс, билет дороже средней ({mean_fare_3:.2f}). Пассажиров:", len(task3))
print(task3.head(10))

task4 = work[work["AgeKnown"].between(20, 40) & (work["Embarked"] == "S")]
print("\nЗадание 4. От 20 до 40 лет, порт S. Пассажиров:", len(task4))
print(task4.head(10))


title("Часть VI. Группировка и агрегирование")
by_class_sex = work.groupby(["Pclass", "Sex"]).agg(
    Passengers=("Survived", "size"),
    MeanAge=("AgeKnown", "mean"),
    SurvivedPct=("Survived", "mean"),
    MeanFare=("Fare", "mean"),
)
by_class_sex["SurvivedPct"] = by_class_sex["SurvivedPct"] * 100
by_class_sex = by_class_sex.round(2).reset_index()
print("[37] Класс и пол:")
print(by_class_sex)

by_port = work.groupby("Embarked").agg(
    Passengers=("Survived", "size"),
    SurvivedPct=("Survived", "mean"),
)
by_port["SurvivedPct"] = (by_port["SurvivedPct"] * 100).round(2)
print("\n[38] Порт посадки:")
print(by_port)

by_class = work.groupby("Pclass")["Survived"].mean() * 100
best_class = by_class.idxmax()
print("\n[39] Доля выживших по классам, %:")
print(by_class.round(2))
print(f"     Больше всего выживших в классе {best_class}: {by_class[best_class]:.2f}%")


title("Часть VII. Сохранение результатов")
df.to_csv(PROCESSED, index=False)
print("[40] Сохранён titanic_processed.csv")

by_class_sex.to_csv(STATISTICS, index=False)
print("[41] Сохранён titanic_statistics.csv")

check = pd.read_csv(PROCESSED)
check_stats = pd.read_csv(STATISTICS)
print("[42] Проверка titanic_processed.csv:")
print("     Размер совпадает:", check.shape == df.shape, check.shape)
print("     Столбцы совпадают:", list(check.columns) == list(df.columns))
print("     Пропуски совпадают:", bool((check.isna().sum() == df.isna().sum()).all()))
print("     Проверка titanic_statistics.csv:", check_stats.shape == by_class_sex.shape, check_stats.shape)
print(check.head())


title("Часть VIII. Выводы")
gaps = missing[missing > 0].sort_values(ascending=False)
gaps_text = ", ".join(f"{name} ({count}, {percent[name]}%)" for name, count in gaps.items())
print(f"[43] Пропуски были в столбцах: {gaps_text if gaps_text else 'нет'}.")
print(f"     Больше всего в {worst}, поэтому его {'удалили' if cabin_share > 50 else 'оставили'}.")

print(f"[44] Размер данных: было {shape_before}, стало {shape_after}.")
print(f"     Возраст: среднее {before[0]:.2f} -> {after[0]:.2f}, медиана {before[1]:.2f} -> {after[1]:.2f},")
print(f"     стандартное отклонение {before[4]:.2f} -> {after[4]:.2f}, известных значений {before[5]:.0f} -> {after[5]:.0f}.")

print(f"[45] Выжили {np.mean(survived[female]) * 100:.1f}% женщин и {np.mean(survived[male]) * 100:.1f}% мужчин.")

print(f"[46] Больше всего выживших в классе {best_class}: {by_class[best_class]:.1f}%.")

print("[47] Самое полезное: isna().sum() для поиска пропусков, fillna и dropna для их")
print("     обработки, фильтрация по условиям, groupby с agg для сводных таблиц, а в NumPy")
print("     маски и nanmean/nanstd для расчётов по группам.")

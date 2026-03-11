import pandas as pd

# ---------- ЧТЕНИЕ ФАЙЛА ----------

df = pd.read_csv("countries.csv")

print("\nПервые строки таблицы:")
print(df.head())


# ---------- 1. САМЫЕ БОЛЬШИЕ И МАЛЕНЬКИЕ ПО ТЕРРИТОРИИ ----------

print("\n10 самых больших стран по территории")
print(df.sort_values("area", ascending=False).head(10)[["name","area"]])

print("\n10 самых маленьких стран по территории")
print(df.sort_values("area").head(10)[["name","area"]])


# ---------- 2. САМЫЕ БОЛЬШИЕ И МАЛЕНЬКИЕ ПО НАСЕЛЕНИЮ ----------

print("\n10 самых населённых стран")
print(df.sort_values("population", ascending=False).head(10)[["name","population"]])

print("\n10 самых малонаселённых стран")
print(df.sort_values("population").head(10)[["name","population"]])


# ---------- 3. ФРАНКОЯЗЫЧНЫЕ СТРАНЫ ----------

print("\nФранкоязычные страны")

fr = df[df["languages"].str.contains("French", na=False)]

print(fr[["name","languages"]])


# ---------- 4. ОСТРОВНЫЕ ГОСУДАРСТВА ----------

print("\nОстровные государства")

islands = df[df["name"].str.contains("Island|Islands", na=False)]

print(islands["name"])


# ---------- 5. СТРАНЫ ЮЖНОГО ПОЛУШАРИЯ ----------

print("\nСтраны южного полушария")

south = df[df["latitude"] < 0]

print(south["name"])


# ---------- 6. ГРУППИРОВКА ----------

print("\nГруппировка по первой букве")

group_letter = df.groupby(df["name"].str[0]).size()

print(group_letter)


print("\nГруппировка по населению")

population_groups = df.groupby(pd.cut(df["population"],5)).size()

print(population_groups)


print("\nГруппировка по территории")

area_groups = df.groupby(pd.cut(df["area"],5)).size()

print(area_groups)


# ---------- 7. СОХРАНЕНИЕ В EXCEL ----------

excel_data = df[[
    "name",
    "capital",
    "population",
    "area",
    "currencies",
    "latitude",
    "longitude"
]]

excel_data.to_excel("countries_output.xlsx", index=False)

print("\nФайл countries_output.xlsx сохранён")

input("\nНажмите Enter для выхода")
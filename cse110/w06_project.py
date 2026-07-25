# Author: Abdulsalam Akorede

# Creativity: This program allows the user to enter a country name and
# displays the minimum, maximum, and average life expectancy for that country.


min_life = 999
max_life = -1

min_country = ""
min_year = 0

max_country = ""
max_year = 0


with open("life-expectancy.csv") as file:
    next(file)

    for line in file:
        parts = line.strip().split(",")

        country = parts[0]
        year = int(parts[2])
        life = float(parts[3])

        print(country, year, life)

        if life < min_life:
            min_life = life
            min_country = country
            min_year = year

        if life > max_life:
            max_life = life
            max_country = country
            max_year = year

print(f"The overall max life expectancy is: {max_life} from {max_country} in {max_year}")
print(f"The overall min life expectancy is: {min_life} from {min_country} in {min_year}")


# ---------- YEAR ANALYSIS ----------

user_year = int(input("\nEnter the year of interest: "))

total_life = 0
count = 0

year_min = 999
year_max = -1

year_min_country = ""
year_max_country = ""

with open("life-expectancy.csv") as file:
    next(file)

    for line in file:
        parts = line.strip().split(",")

        country = parts[0]
        year = int(parts[2])
        life = float(parts[3])

        if year == user_year:
            total_life += life
            count += 1

            if life < year_min:
                year_min = life
                year_min_country = country

            if life > year_max:
                year_max = life
                year_max_country = country

if count > 0:
    average = total_life / count

    print(f"\nFor the year {user_year}:")
    print(f"The average life expectancy across all countries was {average:.2f}")
    print(f"The max life expectancy was in {year_max_country} with {year_max}")
    print(f"The min life expectancy was in {year_min_country} with {year_min}")
else:
    print(f"\nNo data found for the year {user_year}")



# ---------- CREATIVITY: COUNTRY ANALYSIS ----------
user_country = input("\nEnter a country to analyze: ").strip()

country_total = 0
country_count = 0

country_min = 999
country_max = -1

with open("life-expectancy.csv") as file:
    next(file)

    for line in file:
        parts = line.strip().split(",")

        country = parts[0]
        life = float(parts[3])

        if country.lower() == user_country.lower():
            country_total += life
            country_count += 1

            if life < country_min:
                country_min = life

            if life > country_max:
                country_max = life

if country_count > 0:
    country_average = country_total / country_count

    print(f"\nFor {user_country}:")
    print(f"Average life expectancy: {country_average:.2f}")
    print(f"Minimum life expectancy: {country_min}")
    print(f"Maximum life expectancy: {country_max}")
else:
    print(f"\nNo data found for {user_country}.")


# Project Title

## penguins - EDA
    It is the complete analysis of 3 different species of penguins in 3 different Antarctic areas.

## Key Findings
- 1. number of rows is 344 but our describe is showing the data of 342 values only that means 2 rows have no data.

- 2. In the distribution(histogram) of body mass we have more than one bump near (3500, 5000, 5500) from this we can understand that there exists more than one group of penguins data with us, and the spread is from 2700 to 6300 which is a wide range, the left side of it rises quickly so it's right part has large tail, it is right skewed histogram.

- 3. Gentoo averages 5076 g, while Adelie and Chinstrap sit near 3700 g. So the extra bumps on the right of the body mass histogram are the heavier Gentoo penguins, and the big pile on the left is Adelie and Chinstrap overlapping. A histogram with several humps often means several groups mixed together, and the group comparison proved it.

- 4. 

![Main plot](images/flipper_vs_mass.png)
![Subplot](images/body_mass_histogram.png)

## Dataset
- **Source:** `link`:["https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"], "penguins.csv" csv file containing the data.
- **Size:** rows = 344 and columns = 7
- **Columns:** [ [species], [island], [bill_length_mm], [bill_depth_mm],
       [flipper_length_mm], [body_mass_g], [sex] ]

## Approach
1.        In this case we found that NaN value for all the numeric columns are coincide with body_mass_g and all the row is empty we get nothing from this so it's better to drop these rows. NOW we have 9 missing values only in column "sex", every value in that rows is valuable for our analysis but when it comes to "sex" analysis we have to drop those rows with NaN values.

2. What you analyzed
3. Which tools you used

## How to Run
```
pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook EDA.ipynb
```

## Limitations
What this analysis can't tell you, in one or two lines.

## Project Structure
```
penguins-eda/
|-- EDA.ipynb
|-- penguins.csv
|-- README.md
```

What each section is for
Section	Why it matters
Title and summary	Tells a stranger what they're looking at in 5 seconds
Key Findings	This is the part recruiters actually read, so put results near the top
Dataset	Shows you know where your data came from and what's in it
Approach	Shows your decisions, which matter more than the code itself
How to Run	Lets anyone reproduce your work, which is a professional habit
Limitations	Shows honesty and judgment, which stand out in interviews
Structure	Optional, but helpful once a project has several files
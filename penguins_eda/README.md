# Project Title

## penguins - EDA
    It is the complete analysis of 3 different species of penguins in 3 different Antarctic areas.

## Key Findings
- Finding 1, with a number ("Gentoo penguins weigh about 1,300 g more than Adelie")
- Finding 2
- Finding 3

![Main plot](images/main_plot.png)

## Dataset
- **Source:** `link`:["https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"], "penguins.csv" csv file containing the data.
- **Size:** rows = 344 and columns = 7
- **Columns:** [ [species], [island], [bill_length_mm], [bill_depth_mm],
       [flipper_length_mm], [body_mass_g], [sex] ]

## Approach
1. What you cleaned and why (for example "dropped 2 rows with no measurements")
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
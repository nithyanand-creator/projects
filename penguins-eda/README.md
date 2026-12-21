# Palmer Penguins: Exploratory Data Analysis

"Exploratory analysis of 344 penguins from three species (Adelie, Chinstrap, Gentoo) on three Palmer Archipelago islands."

## Key Findings

- 1. Gentoo penguins average 5,076 g, about 1375 g heavier than Adelie (3,701 g). Chinstrap (3,733 g) is almost identical to Adelie

- 2. Gentoo average is 5076 g so the right bumps are due to heavier Gentoo penguins and the averages of Adelie and Chinstrap are 3700, 3733 so the left bumps on the histogram are due to overlapping distributions of both of them.

- 3. The correlation between bill length and bill depth for overall species is negative(-0.24) and inside each species is positive(0.39, 0.65, 0.64), this tells us that from overall data Gentoo has shallow bills and the direction of scatter points is downward for overall species.

- 4. We have no outliers in the data based on the IQR test.

-5. We found that Gentoo is only on Biscoe, Chinstrap is only on Dream and Adelie is on all three islands. 

-6. Flipper length and body mass of penguins are strongly correlated (0.87) from this we can say that heavier penguins have longer flippers.


![Flipper length vs body mass, coloured by species](images/flipper_vs_mass.png)
![Body mass distribution, coloured by species](images/body_mass_histogram.png)

## Dataset
- **Source:** [Palmer Penguins (seaborn-data)](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv)
- **Size:** 344 rows, 7 columns (342 usable after cleaning)
- **Columns:** 
-> species: 3 types of species [Adelie, Chinstrap, Gentoo], 
-> island: 3 different islands [Biscoe, Dream, Torgersen],
-> bill_length_mm: length of the bill measured in mm units,
-> bill_depth_mm: witdh of the bill measured in mm units,
-> flipper_length_mm: length of the flipper measured in mm units,
-> body_mass_g: weight of the penguins measured in grams,
-> sex: MALE/FEMALE (UNKNOWN for NaN values)

## Approach
1. * Dropped 2 rows where all four numeric values are missing.
   * We have 9 rows with NaN values in the column "sex" and labeled 9 missing values with "UNKNOWN".
   * We will drop those 9 rows during the analysis about "sex", because they contain valuable information of four measurements. 
   * Checked outliers with the IQR rule.
   * Compared species with pandas and sql.
   * Examined relationships with scatter plots and correlation heatmaps.

2. `Tools` = url; pandas: [corr, groupby, describe] ; seaborn: [scatterplot, boxplot, heatmap, histplot] ; matplotlib: [subplots] ; find_outliers(function).

## How to Run
```
pip install -r requirements.txt
jupyter notebook EDA.ipynb
```

## Limitations
1. We have the data of only 3 species and 3 islands with which we only analyze the data of those penguins but not the penguins all over the world.
2. We don't have the data of "sex" for 9 penguins, during the analysis of "sex" we have to drop them which is loss because we have all the numeric data in those rows.
3. Correlation only tells us the movement of two features but not the cause for their behaviour.

## Project Structure
```
penguins-eda/
|-- EDA.ipynb
|-- penguins.csv
|-- README.md
|-- images
|-- requirements.txt
```
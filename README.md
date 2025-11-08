# SepSave: Beta-Blockers and Delayed Sepsis Recognition

![SepSave Logo](./assets/sepsave.jpeg)

## Project Overview

This repository contains the analysis for the **SepSave** project, submitted for the Zimam Datathon 2025.

Our analysis investigates the association between beta-blocker use and delayed clinical suspicion of sepsis in hospitalized patients. Using the MIMIC-IV v3.1 database, we found that patients on beta-blockers had a **2.2x longer median time** from hospital admission to a "suspicion of infection" event (defined as blood cultures followed by antibiotics). This delay was associated with a corresponding increase in in-hospital mortality.

Our central hypothesis is that beta-blockers, by blunting inflammatory vital sign responses, may **mask the early signs of sepsis**, leading to delayed diagnosis and treatment.

## Key Finding

![Delay Ratio](./results/infographic_delay_ratio.png)

## Repository Structure

-   **/assets**: Contains the project logo.
-   **/notebooks**: Includes `Data_Table_Display.ipynb`, an exploratory notebook used for initial data digging.
-   **/queries**: Contains `final_analysis.sql`, the definitive SQL query used to generate the summary statistics for this project from the MIMIC-IV database.
-   **/results**: Contains all the final visual assets (plots and tables) generated for the presentation.
-   `main.py`: A self-contained Python script that uses the hardcoded, validated data from our query to reproduce all visual assets in the `/results` folder.
-   `.gitignore`: Standard Python gitignore file.

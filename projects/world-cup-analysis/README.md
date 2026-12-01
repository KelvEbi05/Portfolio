# World Cup Analysis in Power BI

A three-page sports analytics report covering the tournament, individual countries and players. The main interaction links country and player selection to statistics, flags and portraits.

**Data context:** this is a portfolio demonstration built from a supplied dataset labelled World Cup 2026. Results have not been independently verified against an official tournament source. Treat displayed scores and rankings as properties of the supplied data, not verified statements about the real tournament.

## Tournament overview

![Tournament overview](images/tournament-overview.png)

The overview answers how many matches and goals the supplied dataset contains, how scoring changes over match dates, and which players lead scoring. The saved capture displays 104 matches, 308 goals and 48 teams. Match goals exclude shootouts. The overview presents the tournament without a fixed Messi player-focus portrait.

## Team analysis

![Team analysis with Argentina selected](images/team-analysis.png)

Select a country to compare appearances, goals for, goals against, goal difference and expected goals. The flag follows the same selection. The country scorecard lets the reader inspect the displayed totals. Each side counts once per match for team appearances.

## Player analysis

![Player analysis with Emiliano Martinez selected](images/player-analysis.png)

Choose a country, then one player. The portrait, player name and statistics update with that selection. The saved capture shows Emiliano Martínez with 600 minutes and 12 saves in the supplied dataset. Country selectors are synchronized between team and player pages. Clear the player selection before changing countries.

## What I built

- Separate tournament, country and player analysis pages.
- DAX measures for match totals, goals, home/away team performance and player efficiency.
- Country and player image lookup dimensions, linked to the existing model.
- Dynamic flag and portrait displays driven by slicer filter context.
- A dark football dashboard with cyan highlights, bold slicer choices and consistent navigation.

## Files and reproduction

- [Power BI Project](powerbi/World%20Cup%20Analysis.pbip)
- [DAX measure reference](DAX.md)
- [Build steps, image schema and validation notes](BUILD.md)
- [Photo credits](powerbi/Photo%20credit.md)

Download the folder and open the PBIP in Power BI Desktop. The original supplied CSV archive and image lookup CSVs are required for refresh and are not distributed here. The published source expects generic local data folders, explained in the build notes. Screenshots are static previews. The repository does not provide a hosted interactive report.

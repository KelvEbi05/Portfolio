# DAX measure reference

Extracted from the saved TMDL model. Definitions retain their original filter semantics.

## Selected country flag

Table: `country_images`

```dax
IF(HASONEVALUE(country_images[team_id]), SELECTEDVALUE(country_images[flag_image_url]))
```

## Selected country

Table: `country_images`

```dax
SELECTEDVALUE(country_images[country], "Choose a country")
```

## Country hero image

Table: `country_images`

```dax
IF(HASONEVALUE(country_images[team_id]), SELECTEDVALUE(country_images[flag_image_url]))
```

## Completed matches

Table: `matches`

```dax
CALCULATE(DISTINCTCOUNT(matches[match_id]), KEEPFILTERS(matches[status] = "Completed"))
```

## Goals scored

Table: `matches`

```dax
CALCULATE(SUM(matches[home_score]) + SUM(matches[away_score]), KEEPFILTERS(matches[status] = "Completed"))
```

## Goals per match

Table: `matches`

```dax
DIVIDE([Goals scored], [Completed matches])
```

## Expected goals

Table: `matches`

```dax
CALCULATE(SUM(matches[home_xg]) + SUM(matches[away_xg]), KEEPFILTERS(matches[status] = "Completed"))
```

## Team appearances

Table: `matches`

```dax
CALCULATE(COUNTROWS(matches), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[home_team_id])) + CALCULATE(COUNTROWS(matches), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[away_team_id]))
```

## Goals for

Table: `matches`

```dax
CALCULATE(SUM(matches[home_score]), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[home_team_id])) + CALCULATE(SUM(matches[away_score]), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[away_team_id]))
```

## Goals against

Table: `matches`

```dax
CALCULATE(SUM(matches[away_score]), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[home_team_id])) + CALCULATE(SUM(matches[home_score]), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[away_team_id]))
```

## Team expected goals

Table: `matches`

```dax
CALCULATE(SUM(matches[home_xg]), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[home_team_id])) + CALCULATE(SUM(matches[away_xg]), KEEPFILTERS(matches[status] = "Completed"), TREATAS(VALUES(teams[team_id]), matches[away_team_id]))
```

## Goal difference

Table: `matches`

```dax
[Goals for] - [Goals against]
```

## Goals per team match

Table: `matches`

```dax
DIVIDE([Goals for], [Team appearances])
```

## Selected player image

Table: `player_images`

```dax
IF(HASONEVALUE(player_images[player_id]), SELECTEDVALUE(player_images[player_image_url]))
```

## Selected player

Table: `player_images`

```dax
SELECTEDVALUE(player_images[player_name], "Choose a player")
```

## Player image status

Table: `player_images`

```dax
IF(NOT HASONEVALUE(player_images[player_id]), "Select a player to display a portrait", IF(ISBLANK([Selected player image]), "Portrait awaiting verification", SELECTEDVALUE(player_images[position]) & " | " & SELECTEDVALUE(player_images[country])))
```

## Player hero image

Table: `player_images`

```dax
IF(HASONEVALUE(player_images[player_id]), SELECTEDVALUE(player_images[player_image_url]))
```

## Player goals

Table: `player_stats`

```dax
SUM(player_stats[goals])
```

## Leaderboard goals

Table: `player_stats`

```dax
VAR GoalsNow = [Player goals] VAR PositionNow = RANKX(ALLSELECTED(player_stats[player_name]), [Player goals],, DESC, DENSE) RETURN IF(GoalsNow > 0 && PositionNow <= 8, GoalsNow)
```

## Messi goals

Table: `player_stats`

```dax
CALCULATE(SUM(player_stats[goals]), FILTER(ALL(player_stats), CONTAINSSTRING(player_stats[player_name], "Messi")))
```

## Messi assists

Table: `player_stats`

```dax
CALCULATE(SUM(player_stats[assists]), FILTER(ALL(player_stats), CONTAINSSTRING(player_stats[player_name], "Messi")))
```

## Messi appearances

Table: `player_stats`

```dax
CALCULATE(SUM(player_stats[matches_played]), FILTER(ALL(player_stats), CONTAINSSTRING(player_stats[player_name], "Messi")))
```

## Squad players

Table: `player_stats`

```dax
DISTINCTCOUNT(player_stats[player_id])
```

## Player assists

Table: `player_stats`

```dax
SUM(player_stats[assists])
```

## Player minutes

Table: `player_stats`

```dax
SUM(player_stats[minutes_played])
```

## Player starts

Table: `player_stats`

```dax
SUM(player_stats[matches_started])
```

## Goals plus assists

Table: `player_stats`

```dax
[Player goals] + [Player assists]
```

## Goals per 90

Table: `player_stats`

```dax
DIVIDE(90 * [Player goals], [Player minutes])
```

## Top contributions

Table: `player_stats`

```dax
VAR PointsNow = [Goals plus assists] VAR PositionNow = RANKX(ALLSELECTED(player_stats[player_name]), [Goals plus assists],, DESC, DENSE) RETURN IF(PointsNow > 0 && PositionNow <= 8, PointsNow)
```

## Selected player portrait

Table: `player_stats`

```dax
[Selected player image]
```

## Player appearances

Table: `player_stats`

```dax
SUM(player_stats[matches_played])
```

## Player saves

Table: `player_stats`

```dax
SUM(player_stats[saves])
```

## Player clean sheets

Table: `player_stats`

```dax
SUM(player_stats[clean_sheets])
```

## Teams entered

Table: `teams`

```dax
DISTINCTCOUNT(teams[team_id])
```

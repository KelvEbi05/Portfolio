# World Cup Analysis build notes

## Analytical scope

The saved model includes matches, match details/events/lineups, team statistics, squads/players, player statistics, teams, tournament stages, referees and venues. Additional prediction-feature tables remain in the saved source model. Their presence does not establish a trained or validated prediction model.

## Image dimensions

`country_images.csv` holds country name, flag, public image URL, original team ID and FIFA code. An embedded image-display field supports the flag visual. `player_images.csv` holds player name, country, position, player/team IDs, portrait URL, source page and image status.

The original image lookup build documented 48 countries and 1,248 players, including 777 matched portrait links and 471 entries marked Photo needs verification. Missing or unverified portraits should remain labelled rather than being presented as confirmed matches. External image links may change. Review source pages and licenses before adding or republishing photos.

## Relationships and slicers

The active path is `country_images` to `teams` to `player_images` to `player_stats`. The player image dimension also filters squads/players. Original direct team links to those fact tables are inactive to avoid competing active filter paths. Use the unique country/player keys and verify key types before activating relationships.

Team Analysis uses the country dimension to filter statistics and the flag. Player Analysis uses country followed by single-player selection to filter portrait and player measures. Synchronize country slicers between these two pages. Use a dark slicer background, clear labels and visible selection states. Clear the player selection when switching countries.

## Measures

See DAX.md for saved formulas. Match totals restrict relevant calculations to Completed status. Team measures combine home and away roles using TREATAS. Goals per match and goals per 90 use DIVIDE. Verify each measure both without filters and with country/player selections.

## Open and refresh

1. Download `powerbi` with both the Report and SemanticModel folders intact.
2. Open World Cup Analysis.pbip in Power BI Desktop with PBIP/PBIR/TMDL support.
3. Place the original supplied CSV archive in `C:\PowerBIData\world-cup`, or update the Folder.Files expressions consistently. The saved partitions select named CSVs within that folder.
4. Supply the two original image lookup CSVs under `C:\PowerBIData\world-cup\images`, or update their File.Contents expressions.
5. Refresh the model and check row counts, unique dimension keys, missing image status and relationships.
6. Select different countries and players. Confirm that both numbers and displayed images change. Test a player with a verified portrait and one without a portrait.

## Existing validation evidence

The original build notes recorded model queries for Messi and both Martínez players, Desktop checks of other player portraits and statistics, and a Spain flag/team check. The screenshots here were saved during that work. They are evidence of that saved report state, not a fresh test of a published Power BI Service report.

## Limitations

The supplied tournament dataset is not independently verified. Some player rows lack a source attribution. This report demonstrates modelling, DAX, visual design and filter-driven images, not certified sports reporting. Some image lookups need verification and external images may fail offline. The source contains only selected embedded fallback portraits.

## Publication and attribution

The portfolio copy includes report/model definitions and three static Desktop captures. Raw CSVs, cache files and personal source paths are excluded. Existing embedded Messi and Martínez photo credits are retained in `powerbi/Photo credit.md`. The original working project remains unchanged.

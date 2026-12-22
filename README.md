# Airline Flight Delay Pipeline (practice project)

Flow: CSV (data_lake/raw) -> etl.py -> curated / rejected folders -> SQLite database
Local folders stand in for an S3 bucket.

## Run
    python -m unittest -v
    python etl.py

## Jira stories (also your Confluence page outline)
1. Store the raw flight file.
2. Remove duplicate and invalid records.
3. Load clean data into the database and report delays by airport.
4. Add unit tests.
5. Push to GitHub and run through Jenkins.

## Support runbook
If the job fails: read the error, check the input file and column names, fix, rerun, write the root cause.

Jenkinsfile assumes Linux/Mac. On Windows, change `sh` to `bat` and `python3` to `python`.

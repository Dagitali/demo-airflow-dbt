"""Airflow 3 TaskFlow: daily UTC weather ingestion then tested dbt build."""

import os
from datetime import timedelta
from typing import Any

import pendulum
from airflow.sdk import dag, task
from airflow.timetables.interval import CronDataIntervalTimetable

from travel_demo.pipeline import dbt, ingest


@dag(
    dag_id='travel_weather',
    schedule=CronDataIntervalTimetable('0 6 * * *', timezone='UTC'),
    start_date=pendulum.datetime(2026, 11, 28, tz='UTC'),
    catchup=False,
    max_active_runs=1,
    default_args={'retries': 2, 'retry_delay': timedelta(minutes=1)},
    tags=['travel', 'dbt', 'weather'],
)
def travel_weather() -> None:
    """Define the daily extraction and tested dbt task dependency."""

    @task
    def extract(data_interval_start: Any = None) -> str:
        """Load the UTC calendar date of the scheduled interval start.

        Parameters
        ----------
        data_interval_start : datetime
            Airflow-provided timezone-aware scheduled interval start.

        Returns
        -------
        str
            ISO date for the downstream dbt build.

        Raises
        ------
        Exception
            If extraction or partition validation fails.
        """
        day = data_interval_start.date().isoformat()
        ingest(day, fixture=os.environ.get('TRAVEL_FIXTURE') == '1')
        return day

    @task
    def transform(day: str) -> None:
        """Build and test the selected partition with dbt.

        Parameters
        ----------
        day : str
            ISO UTC partition returned by extraction.

        Raises
        ------
        Exception
            If date validation or dbt execution fails.
        """
        dbt('build', day)

    transform(extract())


dag = travel_weather()

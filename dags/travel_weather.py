"""Airflow 3 TaskFlow: daily UTC weather ingestion then tested dbt build."""

import os
from datetime import timedelta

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
def travel_weather():
    @task
    def extract(data_interval_start=None):
        day = data_interval_start.date().isoformat()
        ingest(day, fixture=os.environ.get('TRAVEL_FIXTURE') == '1')
        return day

    @task
    def transform(day):
        dbt('build', day)

    transform(extract())


dag = travel_weather()

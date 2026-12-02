"""Execute the real Airflow 3 DAG without starting a webserver."""

import asyncio
import os
import runpy
from pathlib import Path

os.environ.setdefault('AIRFLOW_HOME', str(Path.cwd() / '.airflow'))
os.environ['AIRFLOW__CORE__LOAD_EXAMPLES'] = 'False'
os.environ['TRAVEL_FIXTURE'] = '1'
os.environ['AIRFLOW__CORE__DAGS_FOLDER'] = str(Path.cwd() / 'dags')

import pendulum
from airflow import settings

dag = runpy.run_path(str(Path.cwd() / 'dags/travel_weather.py'))['dag']
assert set(dag.task_ids) == {'extract', 'transform'}
run = dag.test(logical_date=pendulum.datetime(2026, 11, 30, 6, tz='UTC'))
assert str(run.state) == 'success', run.state

# Airflow's atexit ORM cleanup is synchronous; close its async pool on an event loop.

asyncio.run(settings.dispose_async_engine())

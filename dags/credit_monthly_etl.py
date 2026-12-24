import pendulum
from airflow.sdk import dag, task
from airflow.timetables.interval import CronDataIntervalTimetable
from airflow.providers.postgres.hooks.postgres import PostgresHook

CONN_ID = "warehouse_db"

@dag(
    schedule=CronDataIntervalTimetable("@monthly", timezone="UTC"),
    start_date=pendulum.datetime(2005, 4, 1, tz="UTC"),
    end_date=pendulum.datetime(2005, 9, 1, tz="UTC"),
    catchup=True,
    max_active_runs=1,
    default_args={"retries": 2, "retry_delay": pendulum.duration(seconds=30)},
)

def credit_monthly_etl():

    @task
    def create_table():
        PostgresHook(CONN_ID).run("""
            CREATE SCHEMA IF NOT EXISTS raw;
            CREATE TABLE IF NOT EXISTS raw.credit_monthly (
                month DATE, client_id INT, credit_limit NUMERIC,
                sex INT, education INT, marriage INT, age INT,
                pay_status INT, bill_amount NUMERIC, payment_amount NUMERIC,
                loaded_at TIMESTAMP DEFAULT now()
            );
        """)

    @task
    def load_month(data_interval_start=None):
        month = data_interval_start.strftime("%Y-%m")
        path = f"/opt/airflow/data/monthly/credit_{month}.csv"
        hook = PostgresHook(CONN_ID)
        # Supprimer d'abord le mois : relancer le DAG ne crée pas de doublons
        hook.run("DELETE FROM raw.credit_monthly WHERE month = %s",
                 parameters=(f"{month}-01",))
        hook.copy_expert(
            """COPY raw.credit_monthly
               (month, client_id, credit_limit, sex, education, marriage,
                age, pay_status, bill_amount, payment_amount)
               FROM STDIN WITH CSV HEADER""",
            path,
        )

    create_table() >> load_month()

credit_monthly_etl()
from airflow.sdk import dag, task

@dag(schedule=None, catchup=False)
def test_dag():
    @task
    def hello():
        print("Airflow fonctionne")

    hello()

test_dag()
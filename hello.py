from prefect import flow, task 

@task
def create_message():
    msg = 'Hello from task'
    return(msg)

@flow
def something_else():
    result = 10
    return(result)

@flow(log_prints=True)
def my_flow(name: str = "world"):
    print(f"Hello, {name}!")

if __name__ == "__main__":
    my_flow.deploy(
        name="demo-deployment",
        work_pool_name="workPool-Demo",
        image="my-registry.com/my-docker-image:my-tag",
        push=False # switch to True to push to your image registry
    )  

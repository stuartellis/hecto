import requests
from prefect import flow, task

from hecto import gitlab_client as gl

GITLAB_GROUP_IDS = [
    110504777,
    65803976,
    37257214,
]


@task(retries=3, retry_delay_seconds=[2, 5, 15])
def ping_gitlab(group_id):
    srv = gl.GitLabService(group_id)
    response = requests.get(url=srv.url, headers=srv.headers)
    response.raise_for_status()
    if response.status_code == 200:
        return 0
    else:
        return 1


@flow(name="gitlab-fetch-projects", description="Fetch projects from GitLab")
def gitlab_query():
    groups = []
    for group_id in GITLAB_GROUP_IDS:
        groups.append(ping_gitlab.submit(group_id))


if __name__ == "__main__":
    gitlab_query()

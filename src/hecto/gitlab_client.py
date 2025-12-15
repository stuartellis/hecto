from os import environ


class GitLabService:
    def __init__(self, group_id: int) -> None:
        self.group_id = group_id
        self.token = environ["GITLAB_TOKEN"]
        self.headers = {"PRIVATE-TOKEN": self.token}
        self.url = f"https://gitlab.com/api/v4/groups/{self.group_id}"

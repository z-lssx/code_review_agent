from git import Repo

def get_diff(repo_path="."):
    repo = Repo(repo_path)
    diff = repo.git.diff("HEAD~1", "HEAD")
    return diff

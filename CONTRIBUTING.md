To contribute, make a Pull Request describing what you changed, respond promptly to comments and requests to move the process along. Do not wait for an issue to be assigned to you to begin working, but let someone know you are working on it.

# Development Process

1. If you are a first time contributor:
    -  Go to [vgs_md_prep](https://github.com/vyas-research-group/vgs_md_prep/) and click the "fork" button to create a copy of the project.
    - Clone the project to your local computer:
    ```
    git clone github.com/your-username/vgs_md_prep.git
    ```
    - Change the directory:
    ```
    cd vgs_md_prep
    ```
2. Develop your contribution:
    - Create a branch for the frature you wanto to work on. Since the merge message will appear in the merge message, use a sensible name such as "build-ti-job":
    ```
    git switch -c build-ti-job
    ```
    - Commit locally as you progress using `git add` and `git commit`. Use properly formatted commit message. Write tests and run them locally. Be sure to document changed behavior in docstrings.
3. To submit your contribution:
    - Push your changes back to your fork on github:
    ```
    git push origin build-ti-job
    ``` 
    - Go to GitHub. The new branch will show up with a green Pull Request button. Make sure the title and message are clear, concise, and self- explanatory. Then click the button to submit it.
4. Review process:
    - To update your PR, make your changes on your local repository, commit, run tests, and only if they succeed push to your fork. As soon as those changes are pushed up (to the same branch as before) the PR will update automatically. If you have no idea how to fix the test failures, you may push your changes anyway and ask for help in a PR comment.

# Guidelines

- All code should have tests which pass using pytest.
- All code should be documented.
- All code should be checked with ruff.

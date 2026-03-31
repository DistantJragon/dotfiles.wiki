# Updating

These configurations will probably change continuously
as I find more features to add or find bugs to fix.
If you are using these configurations and not making any changes to them
(which will probably not be the case),
you can simply update them by pulling
the latest changes from the GitHub repository.
The process gets more complicated if
you wish to make personal changes to the configurations.
Sometimes, your changes will conflict with the updates I make.
This wiki page will outline how to manage this issue.

# Setting Up the Repository While Allowing Personal Changes

## Forking the Repository

The first (and optional) step is to fork the repository.
Forking the repository will allow you to store your changes on GitHub,
thus enabling you to keep your changes synchronized across multiple machines,
share your changes,
and keep your changes safe in case something happens to your machine.
If you are not interested in these features, you may skip this step.

You can fork the repository by either:

- Visiting the
  [GitHub repository webpage](https://www.github.com/distantjragon/.dotfiles)
  ([GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo?tool=webui))
  1. Click the "Fork" button in the top right corner of the page.
  2. Edit forking options as you please.
     For example, you can choose to only fork the master branch.
     Other branches will either have incomplete features or
     will have my personal changes that you may not want.
  3. Click "Create fork"
  4. Clone the forked repository to your machine.
- Using the [GitHub CLI](https://cli.github.com/)
  ([GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo?tool=cli))
  1. Navigate to the directory where you want to store the forked repository.
     This location shouldn't matter on Windows.
     On Linux, storing the repository in your home directory
     makes the `stow` command simpler.
  2. Run the following command:  
     `gh repo fork distantjragon/.dotfiles --clone --default-branch-only --remote`
     ([GitHub Docs](https://cli.github.com/manual/gh_repo_fork))
  3. Address any prompts that appear.

The forked repository should now have remotes
set up for both the original repository and your fork.
You can check this by running `git remote -v`.
You should see two remote URLs,
one for the original repository and one for your fork.
If you are missing the remote for the original repository,
you can add it by running:  
`git remote add upstream https://www.github.com/distantjragon/.dotfiles.git`.

## Creating a Personal Branch

The next step is to create a personal branch.
This branch will be used to store your personal changes.
This will allow you to have a clean master branch that
can be updated with the latest changes from the original
repository before rebasing your personal branch
on top of the updated master branch.

1. Create a new branch by running `git branch <branch-name>`.
   Replace `<branch-name>` with the name of your branch.
   I've named my branch "jcfg"
2. Push the new branch to your fork by running
   `git push -u origin <branch-name>`.
3. Switch to the new branch by running
   `git switch <branch-name>`.
   <sup><a href="#footnote1">[1]</a></sup>

Any changes should remain on this branch.
The master branch should be kept clean and updated
with the latest changes from the original repository.
Remember to switch to your personal branch before
making any changes to the configuration files,
and to commit and push your changes to your personal branch
(with appropriate commit messages).

---

<a name="footnote1">1</a>:
   If you are using an older version of Git,
   you may need to use `git checkout <branch-name>` instead.
   [git switch](https://git-scm.com/docs/git-switch) and
   [git restore](https://git-scm.com/docs/git-restore)
   were introduced in Git 2.23.
   git switch and git restore are listed as experimental commands.

# Updating the Repository

To update the repository,
you will need to pull the latest changes from the original repository
and rebase your personal branch on top of the updated master branch.
This process will allow you to keep your personal changes while
also staying up-to-date with the latest changes from the original repository.

1. Fetch the latest changes from the original repository by running
   `git fetch upstream`.
2. Switch to the master branch by running
   `git switch master`.
3. Merge the latest changes from the original repository by running
   `git merge upstream/master`.
4. Switch to your personal branch by running
   `git switch <branch-name>`.
5. Rebase your personal branch on top of the updated master branch by running
   `git rebase master`.
   <sup><a href="#footnote2">[2]</a></sup>
6. Address any conflicts that may arise during the rebase process.
   You can use `git status` to check the status of the rebase and
   `git rebase --continue` to continue the rebase after resolving conflicts.
   You can also use `git rebase --abort` to abort the rebase process and
   return to the state before the rebase should you need to use
   the configuration files and can't quickly resolve the conflicts.
7. Push the updated personal branch to your fork by running
   `git push` if you forked the repository.
   If you did not fork the repository, this step can't be completed.

---

<a name="footnote2">2</a>:
   [git rebase](https://git-scm.com/docs/git-rebase) rewrites commit history.
   If you are working in a shared repository,
   you should avoid using git rebase on shared branches.
   If you are working on a personal branch,
   you can use git rebase to keep your changes
   on top of all the commits in the master branch.
   Be cautious when using git rebase,
   as it can lead to lost work if used irresponsibly.

#!/usr/bin/env python3
"""Publish the course in one step: the only command needed to release a change.

    python3 scripts/publish.py -m "Part 3: add the exponential practice"

From the course folder, on branch main, it:

1. brings main up to date with GitHub (fast-forward only);
2. exports the newest PowerPoint decks in decks/pptx/ to PDF and copies their R scripts
   (scripts/deck_sources.py);
3. builds and checks everything: notebooks, website, lecture-note PDFs, both ZIPs
   (scripts/build-course.py);
4. refreshes the README student links;
5. commits the changed course files and pushes main to GitHub;
6. deploys the website and attaches the student downloads to the GitHub Release
   (scripts/publish-course.py), then checks the live files (scripts/verify-live-course.py).

Untracked files are never added automatically; the script lists them so you can decide.
Use --no-deploy to stop after the push.
"""
from pathlib import Path
import argparse, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from course_documents import DECK_FILES


def git(*args, check=True):
    return subprocess.run(['git', *args], cwd=ROOT, check=check, text=True, capture_output=True).stdout.strip()


def step(title, *command):
    print(f'\n== {title}', flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('-m', '--message', default='Publish course update', help='commit message')
    parser.add_argument('--no-deploy', action='store_true', help='commit and push, but do not deploy')
    args = parser.parse_args()

    if git('rev-parse', '--abbrev-ref', 'HEAD') != 'main':
        sys.exit('Publish from branch main: git switch main')
    if git('diff', '--name-only', '--diff-filter=U'):
        sys.exit('Resolve the merge conflicts first.')
    print('== Updating main from GitHub', flush=True)
    git('fetch', 'origin', 'main')
    if git('rev-list', '--count', 'HEAD..origin/main') != '0':
        stashed = git('status', '--porcelain', '--untracked-files=no') != ''
        if stashed:
            git('stash', 'push', '-m', 'publish.py: local changes during update')
        git('merge', '--ff-only', 'origin/main')
        if stashed:
            git('stash', 'pop')

    step('Exporting PowerPoint decks', 'python3', 'scripts/deck_sources.py')
    step('Building and checking the course', 'python3', 'scripts/build-course.py')
    step('Refreshing README student links', 'python3', 'scripts/publish-release.py', '--write-readme', '--no-push')

    print('\n== Committing and pushing', flush=True)
    git('add', '-u')
    git('add', '--', *DECK_FILES, 'README.md')
    if git('diff', '--cached', '--name-only'):
        print(git('diff', '--cached', '--stat'))
        git('commit', '-m', args.message)
    else:
        print('No source changes to commit.')
    git('push', 'origin', 'main')
    untracked = git('ls-files', '--others', '--exclude-standard')
    if untracked:
        print('Not included (untracked; add them yourself if they belong to the course):\n' + untracked)

    if args.no_deploy:
        print('\nPushed. Website and downloads were not updated (--no-deploy).')
        return
    step('Deploying the website and the student downloads', 'python3', 'scripts/publish-course.py', '--skip-render')
    step('Checking the live website', 'python3', 'scripts/verify-live-course.py')
    print('\nPublished', git('rev-parse', '--short', 'HEAD'),
          '\nStudents: https://github.com/msfasha/307312-Applied-Statistics#readme')


if __name__ == '__main__':
    main()

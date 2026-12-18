# Course website and repository settings

The [standalone course](docs/index.html) can be opened directly in a browser. It stores completed lessons and challenge days in local storage for this browser and origin. Clearing site data or switching devices can lose progress. No account or analytics. Source files and external readings require internet access.

## Refresh the site

Install [Pandoc 3](https://pandoc.org/installing.html) plus Graphviz and Python 3.10+. Run these commands from the root after changing lessons or site templates. Commit the regenerated HTML with your edits.

```sh
python3 site/build.py
python3 check.py
python3 -m unittest
```

## Publish after merging into main

Under Settings → Pages select Deploy from a branch, main and /docs. Save and check the deployment under Actions. Verify the lesson links and progress on the published site. Add the resulting address to the repository About section.

Suggested topics for the About section can also be added with GitHub CLI from this checkout.

```sh
gh repo edit decodified-tech/forward-deployed-engineering --add-topic forward-deployed-engineering,ai-engineering,rag,llm,learning-roadmap,python,system-design,ai-agents
```

[Course map](README.md)

# Personal website

This site uses Hugo. It publishes to GitHub Pages from the `main` branch.

## Local development

Install Hugo 0.173.1, then run:

```sh
hugo server
```

Build the site with `hugo`. Run the site tests with:

```sh
python3 -m unittest discover -s test
```

GitHub Pages must use **GitHub Actions** as its publishing source.

# wintersummer01.github.io

Source for [Dongha Choi's personal website](https://wintersummer01.github.io): projects, publications, system demonstrations, news, and CV.

Built with [Jekyll](https://jekyllrb.com/) and the [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) theme. Every push to `main` is built and deployed to GitHub Pages by [`.github/workflows/pages-deploy.yml`](.github/workflows/pages-deploy.yml).

## Where things live

| To change | Edit |
| --- | --- |
| Home page (profile, education, demonstrations, awards, experience, skills) | `index.md` |
| Project cards and their order (the first three appear on the home page) | `_data/projects.yml` |
| Project detail pages | `_projects/<slug>.md` |
| Publications (listed in display order, grouped by `year`) | `_data/publications.yml` |
| News | `_data/news.yml` |
| Demonstration, award, and experience detail pages | `_demonstrations/`, `_awards/`, `_experiences/` |
| Sidebar menu and social links | `_includes/sidebar.html`, `_data/profile_links.yml` |
| CV PDF | `tools/build_cv.py` |
| Custom styles | `assets/css/project-showcase.css` |

Detail pages can list `related_projects` (project slugs) in their front matter to show a "Related Works" section.

## Run locally

```shell
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>. Restart the server after editing `_config.yml`.

## Rebuild the CV

```shell
pip install reportlab
python tools/build_cv.py
```

This overwrites `assets/pdf/Dongha_Choi_CV.pdf`.

## License

The site is based on the Chirpy Starter, released under the [MIT License](LICENSE).

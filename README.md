# IB | Final Project 7

## Публикация сайта

[Quarto site](.github/workflows/pages.yml) собирает сайт из QMD для каждого
pull request в `master`. При обновлении `master` после слияния или прямого
push GitHub Actions повторяет сборку и публикует результат в GitHub Pages.
Папка `docs` из Git в сборке не используется. Результат сборки и публикации виден на вкладке **Actions**.

## Локальная сборка

Версия R и версии пакетов зафиксированы в `renv.lock`. GitHub Actions
восстанавливает их перед сборкой. Для первой локальной сборки и после
обновления `renv.lock` выполните в корне проекта

```sh
Rscript -e 'renv::restore(prompt = FALSE)'
quarto render --to html
```

После изменения зависимостей выполните `renv::snapshot()` в R и проверьте
изменения в `renv.lock`. В Git хранятся `.Rprofile`, `renv.lock`,
`renv/activate.R`, `renv/settings.json` и `renv/.gitignore`.

Некоторые страницы предобработки записывают файлы в `data/`, поэтому для
полной проверки лучше использовать отдельную копию репозитория.

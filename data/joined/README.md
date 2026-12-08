# Краткое описание таблиц

## ./
1. **general_info** - Общая информация о студентах (входная анкета)
  - id, name, year (год поступления), 
  - state (страна), city (город), job_general_cat, clin_background (T/F)
      - ИИ парсинг, см. ../restored_structure_cities_job.csv, ../restored_structure_audit.csv
      - За деталями - к Антону :)
  - is_ib_alumini (T/F)
  - sex, age (см. ../demographics_at_admission/ПРОЧИТАЙТЕ.md)

2. **is_expelled** - Факт отчисления
    - id, expelled (T/F)

## entrance/
1. **entry_test_scores** - Баллы за тест (`длинный формат`). Если тест сдавался дважды - баллы за вторую попытку.
    - id, q (код вопроса), score (0/1)
2. **entry_test_days** - День сдачи
    - id, day (1/2), twice_a_year (было ли две попытки, T/F)

    `NB`: извлечь из открытых ответов, были ли в предыдущие года попытки отбора / отчисление

3. **entry_summed_scores** - Сумма и максимум за тест и за ТЗ
    - id, test_score, test_max (макс. сумма баллов), clin (ТЗ), clin_max (макс. балл за ТЗ)
   
   `NB`: в 2024 сумма в первый день 15, во второй - 17 (+2 по статистике)
    
## final/
1. **courses** - Список дисциплин по годам
    - id, course, year, full_name
        - Характеристики дисциплины конкретного года
    - joined
        - Название, которое связывает дисциплины сквозь года. В основном совпадает с  `course`. Исключением являются случаи, когда joined дисциплина в конкретном году была представлена несколькими. Например, в 2021 `course = tv` и `course = stats` имеют общую `joined = tv_stats`. 
    - consists_of
        - `joined` дисциплина, которая в конкретном году не была представлена отдельно, но входила в состав другой. Например, в 2021 `ebm` входило в `regulatory`, т.о. `regulatory` *consists_of* `ebm`.
2. **final_grades** - Итоговые оценки
    - stud_id, course_id (id из **courses**), score, max_score
        - зачет - score=0/1 из max_score=1
        - A,B,C,D,E -> 5, 4.5, 4, 3.5, 3 из max_score=5
        - индустриальная биоинформатика: Stepik,зачет,отлично -> 3,4,5 из max_score=5

3. **22_tmp_final_grades** - Временные оценки 2022 г.
    `NB`: Оценки 2022 - пока что суррогат из оценок за ДЗ


## homeworks/

1. **hw_grades** - Оценки за ДЗ. Если по дисциплине нет вкладки с ДЗ, оценка берется из аттестата с пометкой `hw_raw = final_grade`
    - stud_id, course_id (ссылка на final/courses), hw_raw, hw_num (No. ДЗ внутри дисциплины), score, max_score
        - hw_raw содержит доп.информацию о ДЗ (сроки, тип или факт того, что оценка взята из аттестата)

    `NB`
    - 2021:
        - Оценок за ДЗ в 2021 нет. Копипаст.
    - 2023:
        - ?зачет = if_else(итоговая оценка > 60, 1, 0)
        - итоговая оценка = среднее(оценки за ДЗ из 100 баллов)
    - 2024:
        - ? stat_prog в data_manag
        - medical_data в ebm
    - 2025:
        - stat_prog в data_manag
        - ? biostat_add == survival?
        - ? регуляторика тест на 25 баллов? Есть 26
        - medical_data есть и в ebm, и отдельно (в аттестате только ebm)

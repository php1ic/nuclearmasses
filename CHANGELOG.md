# Changelog

## [?.?.?] - 2026-12-??
- [#38](https://github.com/php1ic/nuclearmasses/pull/38)
  * Decide on a logo and create a script that can generate it [#14](https://github.com/php1ic/nuclearmasses/issues/14).
  * Add a profiling script to both time and profile the initial parsing of the files
- The type checker `ty` was released as v1.0 so update any documentation to use that instead of mypy.
- [#39](https://github.com/php1ic/nuclearmasses/pull/39)
  * Add the 2026 data and confirm it is correctly parsed [#37](https://github.com/php1ic/nuclearmasses/issues/37).
- [#40](https://github.com/php1ic/nuclearmasses/pull/40)
  * BUG FIX: Correctly assign half-life values to stable isotopes in the NUBASE data sets
  * Cache the parsing of decay modes to get a nice speedup

## [0.8.0] - 2026-11-22
- [#36](https://github.com/php1ic/nuclearmasses/pull/36)
  * Start parsing non ground-state data from the NUBASE files, resolving [#7](https://github.com/php1ic/nuclearmasses/issues/7).
- Add python 3.15 to the CI matrix and update to run coverage against it.

## [0.7.2] - BREAKING(ISH) - 2026-11-11
- Github was having issues so 0.7.0 and 0.7.1 were not released or pushed to pypi as the CI pipelines failed.
- [#35](https://github.com/php1ic/nuclearmasses/pull/35)
  * Use SI prefixes for time and half-life units
  * Correct known issues with the datafiles in a single function, and immediately after the initial ingestion. 

## [0.7.1] - BREAKING(ISH) - 2026-11-09
- No changes. Internal server error on GitHub caused the CI and thus release process to fail. Bumping version so new tag can be pushed.

## [0.7.0] - BREAKING(ISH) - 2026-11-09
- Require pandas version 3.
- Possible breaking change with [#34](https://github.com/php1ic/nuclearmasses/pull/34) resolving [#6](https://github.com/php1ic/nuclearmasses/issues/6)
  * We now parse the final field in the NUBASE file and store details about the decay mode(s) in a easy to access form.
  * The data from the file in its raw form is now in a column called `DecayModesRaw` and the original `DeacyModes` column contains the parsed data.

## [0.6.2] - 2026-10-03
- No change again. The mistake was not updating the version in pyproject.toml which has now been done.

## [0.6.1] - 2016-10-03
- No changes. I messed up pushing and creating a release so need to push a new tag to start the release pipeline.

## [0.6.0] - 2026-10-03
- Small tidy up of redundant code [dfe4bf69](https://github.com/php1ic/nuclearmasses/commit/dfe4bf693d32ba00e23c271f59e3eaa6f4115540)
- Add documentation files for a page on readthedocs (https://nuclearmasses.readthedocs.io/en/latest/)
  * README file is now much simpler and points users to the documentation page.
  * Added a CONTRIBUTING file for those that wish to contribute.

## [0.5.0] - 2026-05-19
- Update AME parsing to `join` the dataframes rather than `merge` and avoid the creation of temporary frames.
- [#31](https://github.com/php1ic/nuclearmasses/pull/31)
  * Rename `HalfLifeErrorSeconds` to `HalfLifeSecondsError` to be consistent with other parameter naming.
  * Ensure all types are nullable so missing values are stored as [pd.NA](https://pandas.pydata.org/docs/reference/api/pandas.NA.html#pandas.NA). [#30](https://github.com/php1ic/nuclearmasses/pull/30)
  * Re-write [parse_half_life](https://github.com/php1ic/nuclearmasses/blob/main/src/nuclearmasses/io/nubase_parse.py#L141) to avoid multiple types conversions.

## [0.4.0] - 2026-05-03
- [#27](https://github.com/php1ic/nuclearmasses/pull/27)
  * Refactor Converter class in utils into separate modules.
  * Update how the column locations of the parameters are set and accessed.

## [0.3.0] - 2026-04-28
- [#26](https://github.com/php1ic/nuclearmasses/pull/26)
  * Optimise initial parsing of the files.
  * Remove numpy as dependency and shift pytest to the optional dev dependency.

## [0.2.0] - 2026-04-18
- Allow users to add their own data to the mass table with `add_user_data()` [#25](https://github.com/php1ic/nuclearmasses/pull/25)

## [0.1.0] - BREAKING CHANGES - 2026-04-05
- BREAKING: Users now access the full dataframe via `.data` and we no longer make the `TableYear` column the index [#24](https://github.com/php1ic/nuclearmasses/pull/24)
- Significant restructuring code layout. No change to functionality.

## [0.0.5] - 2026-03-22
- Fix bug that was creating a new column to update a single value, rather than updating value in existing column [a420c33](https://github.com/php1ic/nuclearmasses/commit/a420c332d1ff76ed32156c2f4d6e86c9e4e2375f)
- Refactor NUBASE parsing [#15](https://github.com/php1ic/nuclearmasses/issues/15)
- Remove use of try/catch block when parsing the files [#16](https://github.com/php1ic/nuclearmasses/issues/16)

## [0.0.4] - BREAKING CHANGES - 2026-03-14
- BREAKING: Change project structure to aid scalability and maintainability [#10](https://github.com/php1ic/nuclearmasses/issues/10)
  * Accessing the top level mass table has not changed, but the user **must** import via a submodule, e.g. `io` or `utils` to use the underlying functions.

## [0.0.3] - 2026-02-21
- Change file parsing to make use of the read_fwf() in pandas [#2](https://github.com/php1ic/nuclearmasses/pull/2)
- Add various static code checker configs (isort, ruff, mypy) and make necessary changes [#8](https://github.com/php1ic/nuclearmasses/pull/8)
- Create new columns that contain half-life values, and their error, in seconds [#9](https://github.com/php1ic/nuclearmasses/pull/9)
- Update parsing to fix bug related to pandas [v3 migration](https://pandas.pydata.org/docs/dev/user_guide/migration.html#brief-introduction-to-the-new-default-string-dtype) [62cc9d08](https://github.com/php1ic/nuclearmasses/commit/62cc9d08427052fb9cc841369f11f71de16743ac)
- Automate deployment to pypi when a new version (tag) is created [#3](https://github.com/php1ic/nuclearmasses/issues/3)

## [0.0.2] - 2026-02-21
- Version bump to test auto deployment to pypi. Included here so future readers don't wonder why it was skipped

## [0.0.1] - 2025-03-25
- Initial version and release

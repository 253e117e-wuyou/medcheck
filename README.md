# MedCheck

[![test](https://github.com/253e117e-wuyou/medcheck/actions/workflows/test.yml/badge.svg)](https://github.com/253e117e-wuyou/medcheck/actions/workflows/test.yml)

MedCheck is a simple command-line application for managing daily medication schedules.

Users can register the name of a medication, when it should be taken, and the dosage. They can also mark medications as completed and display only medications that have not yet been taken.

> MedCheck is intended only as a personal medication-recording tool and does not provide medical advice.

## Features

- Add a medication schedule
- Display all medication schedules
- Mark a medication as completed
- Display only pending medications
- Handle invalid menu input

## Installation

This project uses `uv` for Python project and dependency management.

Clone the repository and install the dependencies:

```bash
git clone https://github.com/253e117e-wuyou/medcheck.git
cd medcheck
uv sync
```

## Usage

Run MedCheck with:

```bash
uv run medcheck
```

The following menu will be displayed:

```text
========================
        MedCheck
========================
1. 服薬予定を追加
2. 服薬予定を表示
3. 服薬済みにする
4. 未服用のみ表示
0. 終了
```

### Example

A medication can be registered as follows:

```text
薬の名前: ビタミンC
服用タイミング: 朝食後
1回の量: 1錠
追加しました。
```

The registered schedule can then be displayed:

```text
今日の服薬予定
[ ] ビタミンC | 朝食後 | 1錠
```

After marking it as completed:

```text
[x] ビタミンC | 朝食後 | 1錠
```

## Development

Install all project and development dependencies with:

```bash
uv sync
```

The source code is located in:

```text
src/medcheck/
```

The tests are located in:

```text
tests/
```

## Testing

Run the unit tests with:

```bash
uv run pytest
```

## Type Checking

Run static type checking with:

```bash
uv run mypy src/
```

## Continuous Integration

GitHub Actions automatically runs the unit tests and type checking on pushes and pull requests.

The workflow is defined in:

```text
.github/workflows/test.yml
```

## License

This project is distributed under the terms of the license included in the `LICENSE` file.
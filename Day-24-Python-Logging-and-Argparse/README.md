# Day 24: Python Logging and Command-Line Arguments (argparse)

## Overview
Logging gives programs a professional, filterable record of what happened. `argparse` turns scripts into proper command-line tools with options and automatic help.

## Learning Objectives
- Use log levels and `basicConfig`
- Log to console and files with custom formats
- Record tracebacks with `logger.exception()`
- Use handlers and named loggers
- Build CLI tools with positional arguments, options and flags

## Concepts Covered
- DEBUG, INFO, WARNING, ERROR, CRITICAL
- `getLogger(__name__)`, handlers, formatters
- `argparse`: positional, optional, `type`, `choices`, `store_true`
- Subcommands (`add_subparsers`)

## Folder Structure
- `programs/` — 6 concept demos
- `practice/` — 5 exercises
- `mini_project/` — CLI Task Tracker with Logging

## Programs
| File | Description |
|---|---|
| 01_logging_basics.py | Log levels |
| 02_format_and_file.py | File logging with format |
| 03_named_logger.py | Named logger best practice |
| 04_exception_logging.py | Tracebacks with `exception()` |
| 05_handlers.py | Console and file handlers |
| 06_argparse_basics.py | Basic CLI arguments |

## Practice Exercises
1. Application logger
2. Safe divide with logging
3. Dual-handler logger
4. Calculator CLI
5. File statistics CLI

## Mini Project
**CLI Task Tracker with Logging**: add, list, complete and delete tasks from the terminal, with every action logged.

## How to Run
```bash
cd Day-24-Python-Logging-and-Argparse/programs
python 01_logging_basics.py
python 06_argparse_basics.py Tejas --times 2
```

## Skills Gained
Professional debugging, log management, building command-line tools.

## Author
Tejas — ECE student | Python Learning Journey
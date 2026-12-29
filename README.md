# inventory-app
Untitled full-stack inventory application based in python with a SQLite database for self-hosting capabilities and priority.

> **Current scope:** This project is guided by a local-first development using an SQLite database to store data onto the host machine. Future iterations of the project will include Docker configurations for a reproducable build meant for self-hosting.

## Run the app

No instructions for current build; currently working on foundations of the application.

## Project files

- `users.py` — user database creation and management.
- `logger.py` — project logger with variable log levels for DEBUG, INFO, WARNING, ERROR, and CRITICAL.
- `requirements.txt` — Project requirements.

## Testing

There is currently no automated test suite configured.

## Design decisions and project-owner notes

| Topic | Current implementation / initial assumption | My decision and rationale |
| --- | --- | --- |

## AI use and attribution

> AI assistance was used to draft the original version of this README and aiding in the development of the project. All code was proofread and adjusted to personal preferences and specifications as needed. Due to the nature of my experience level at the time of creating this project, complex code blocks are usually simplified for better digestion and understanding of the code by the author (myself). Any code personally deemed too complex or advanced was researched for a better understanding of the functionalities and reasonings behind the code, usually for identifying areas in which the code can be simplified for a better personal understanding.

- **AI tools used:** _GitHub Copilot_
- **How AI was used for code, tests, or design:**
    - _Feature implementations._
    - _Design changes._
    - _Testing generated during implmentation._
    - _Commit messages._
- **Human review or changes made to AI-assisted work:**
    - _Visual touch ups._
    - _Review and as-needed modification of code prior to implementation._
    - _Application testing after new feature implementations._

### Notable alterations or research in response to generated code

| Change | Original Implementation | My change and/or rationale |
| --- | --- | --- |
|Adjusting how the logger prints variables for better code understanding.| Initially encountered in `users.py`, when impmenting code to log application actions, Copilot decided to impmenet them in a format I have not worked with before: `logger.debug("Initializing logger for %s", __name__)`. In particular, I've never worked with the `%s` placeholder.|After looking into the placeholder (`%s`) deeper, I've determined that it is primarily used to determine at what step the string is evaluated. Using an f-string will build the string before calling the logger but using the setup with the placeholder (`%s`) will build the string after the logger is called. 
**Due to the difference not currently impacting my project, I will revert to using f-strings for ease of personal readabilitiy and understanding.**|
# PathClean: A Bug Fixer for File Paths

PathClean is a Python based bug fixer for Windows with a focus on Windows file path errors in Python code files and path commands in the terminal.

**Feel free to take PathClean for a test run!**
However, please do not make changes directly to this repository.

## Project Overview

PathClean uses static analysis to detect Windows path bugs, and outputs a report of the errors detected, separated by bug type, for
the user to see what needs fixed in the code without forcing the user to navigate complicated tracebacks to debug their code after
a crash. The idea is eventually that PathClean is automatically passed all path commands and analyzes them for possible bugs ahead
of time.

This project uses the python Abstract Syntax Tree package, Z3, an SMT solver, in conjunction with a symbolic analysis approach, and
regular expressions to conduct static analysis. PathClean utilizes an architecture designed to create multiple layers of "defense"
against file path bugs. First, the regular expression attempts to identify paths that follow constraints, but may contain harder to
find errors that would fail in a Windows context, even if the regular expression can identify the value as a file path. Next, the Z3
SMT solver is used. It is especially pertinent for when a python code file is dynamically building Windows file paths throughout a
program, rather than hard-coding it, but symbolic analysis through Z3 and constraints is also the second layer of analysis for when the
regular expressions can't handle every bug. Please note that the Z3 SMT solver is only able to guess at what may be a dangerous path when
any form of user-driven input is involved as it is not running the code in real time. After the symbolic execution phase, the Python Abstract
Syntax Tree with a series of well-defined rules based on the constraints of the\Windows file path design, is used if the bugs are still
not found. If the Abstract Syntax Tree fails, PathClean uses an ACP approach in conjunctions with the OpenCode AI server. This allows for
more versatility as newer bugs become known as there are constantly new bugs being discovered. By connecting with ACP, I am able to
communicate programatically with the OpenCode AI server and pass it a prompt containing broken code, analysis results, and a clear description
of the information I would like to recieve back. I am also able to engage in an iterative querying with few shot approach that allows the server
to iterate on the prompt a few times before giving back a hopefully correct set of suggestions. After coming up with a possible solution,
PathClean passes the cleanest version it has back out and the suggested corrections are printed to the terminal. The connection with OpenCode is
used as a last resort to attempt to best mitigate the risk of AI dependency and users possibly implementing false negative and false positive
suggestions without evaluating whether the fix is the best option to solve the problem.

**Please Note:** PathClean is in its 1.0.0 version release, but there may still be bugs and fixes to come as larger evaluations
of the tool are performed for the first time in the coming months. If you find a bug, please feel free to raise an issue in the
issue tracker.

## Research Context

The context for the research and creation of PathClean is that Windows path commands are very distinct and different from Mac
and Linux commands. In addition, in the computer science department at Allegheny College, there are not many Windows users
among students who are knowledgable, or have been in the department long enough to learn the correct procedures for doing basic
things with github and traversing file systems. With this, the faculty members usually lean towards Mac or Linux systems, so a
lot of being a Windows user on campus becomes learning as you go and always looking things up.

I have a passion for computer science and have been helping out in the department as a Technical Leader, or TL. I would love to
help Windows people learn and find a passion for coding and computer science, but I am one person with a finite amount of time.
With a tool like PathClean, students can learn from their mistakes and become better at recognizing file path bugs that may
result in a crash for the next time.

## Installation

To install PathClean first clone the repository code using your terminal of choice. Then, make sure you have pip or uv
installed. Finally, get into the PathClean directory and use the corresponding command to install the PathClean package for the
cli functionality.

``` cmd
- For uv Users: uv install .
- For pip Users: pip install .
```

This command connects with the setup script that will install all dependencies for the cli functionality and PathClean as a
whole.

## Tool Usage

PathClean is intended to be used with the intention of having an educational purpose and is geared toward mainly beginners in
the computer science industry that may be new to navigating file systems and would thus benefit from the feedback PathClean will
provide. PathClean is also currently based in just Windows file path command errors, so its primary use is for Windows users,
though those hoping to develop for Windows may also find the tool helpful for their needs. There are also plans for future work in
expanding to supporting other operating systems, mainly Mac and Linux machines.

### CLI Usage Hints and Examples

The command should look like this:

``` cmd
pathclean --script-path or --path-command [enter path or command here in quotes]
```

A real-world example of the PathClean command on a file path command would look like this:

``` cmd
pathclean --path-command "cd C:\github\TL_Stuff"
```

The path-command flag is used because there is a file path command being passed as the input to clean, so
PathClean knows to look at the input rather than using the input to find the location of a Python code file.

Another real-world example of the PathClean command on a Python code file would look like this:

``` cmd
pathclean --script-path "demo_suite\all_bugs.py"
```

The script-path flag is used because there is a path to a Python code file being passed so WinClean knows where to find the
file it needs to clean, and that it is not looking for a path command.

#### Script Path and Path Command Flags

This duo of flags can either be for a script path or an individual path command. A script path is used when you want to pass a
whole python file to WinClean. A path command is used when you want to look at an individual command. Either command can be
used for analysis and detection of bugs.

``` cmd
- --script-path "test_suite\test_path_dynamic.py"
- --path_command "cd \Users\a\github"
```

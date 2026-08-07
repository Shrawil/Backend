# NinIDE — Django Development Environment

NinIDE is a lightweight, browser-based development environment built specifically for working with Django projects.

The project started from a simple problem: I wanted a development environment focused specifically on Django, but couldn't find one that matched the workflow I wanted. Instead of adapting to an existing tool, I decided to build my own.

---

## Overview

NinIDE provides a web-based workspace for creating, managing, editing, and running Django projects.

The goal is to bring common Django development tasks into a single interface while also providing a practical way to understand how development environments work internally.

### Current capabilities

- Create and manage Django projects
- Browse project directories through a file explorer
- Create and manage files
- Edit project files
- Run Django development servers
- Access projects through their local development URLs
- Browser-based development workflow
- Dynamic project and file management
- JavaScript-powered interactive file explorer

---

## Why I Built This

Most development environments are designed to support many different languages and frameworks.

I wanted to experiment with something more focused:

> **What would an IDE designed specifically around Django development look like?**

Instead of simply using an existing IDE, I decided to build the environment myself.

This project has also become a practical learning experience for understanding how a development environment interacts with:

- Filesystems
- Processes
- Python
- Django
- HTTP requests
- Templates
- JavaScript
- Project structure
- Development servers

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend logic |
| Django | Web framework and application backend |
| HTML | Interface structure |
| CSS | Styling and layout |
| JavaScript | Interactive IDE functionality |
| SQLite | Development database |

---

## Architecture

NinIDE itself is a Django application.

A simplified representation of the architecture:

```text
                  ┌─────────────────────┐
                  │      Browser        │
                  │                     │
                  │  NinIDE Interface   │
                  └──────────┬──────────┘
                             │
                             │ HTTP
                             ▼
                  ┌─────────────────────┐
                  │       Django       │
                  │                     │
                  │   Views / Routing   │
                  └──────────┬──────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
         File System      Database      Processes
              │              │              │
              │              │              │
              ▼              ▼              ▼
        Project Files     Project Data   Django Server

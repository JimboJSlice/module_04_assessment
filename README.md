# Game Tracker – Flask & PostgreSQL Assignment

## Description

Game Tracker is a database-driven web application built with Flask, SQLAlchemy and PostgreSQL. It lets users browse a catalogue of video games, add new games, and build a personal **Game List** where each game can be given a play status, a rating and a written review.

The application demonstrates a full set of CRUD operations (Create, Read, Update, Delete) across related database tables, with all pages generated dynamically from database data using Jinja templates. The interface is built with HTML and CSS.

## Live Site

**Deployed app (Render):** `https://module-04-assessment.onrender.com`

**Database:** PostgreSQL hosted on Neon.

## Features

- **View Games:** Browse every game in the catalogue in a responsive grid, showing cover image, genre, release year and platforms.
- **Add a Game:** Create a new game with a title, description, image URL, genre, release year and one or more platforms.
- **Edit a Game:** Update any game's details and platforms.
- **Delete a Game:** Remove a game from the catalogue.
- **Game List:** Add games to a personal list and view them with their status, rating and review.
- **Filter by Status:** Filter the Game List by _All_, _Backlog_, _Playing_ or _Completed_.
- **Edit a List Entry:** Change a game's status, rating (1–10) and review.
- **Remove from List:** Delete an entry from the Game List without deleting the game itself.
- **Seed Data:** On first start the app creates its tables and fills them with a demo user, platforms and example games.
- **Responsive Design:** Adapts to desktop, tablet and mobile screens.

## Tech Stack

- **Python / Flask:** Routing, request handling and template rendering.
- **Flask-SQLAlchemy:** SQLAlchemy model classes used to create and manage all database records.
- **PostgreSQL (Neon):** Hosted relational database.
- **Jinja:** Templates that render database data into HTML.
- **HTML and CSS:** Page structure and styling.
- **Gunicorn:** Production web server used on Render.
- **Render:** Hosting for the Flask application.                                                                  |

## Database Design

The schema contains five tables. A conceptual and logical ERD are included in the project folder.

### Tables

**`users`**

| Column  | Type        | Notes            |
| ------- | ----------- | ---------------- |
| `id`    | Integer     | Primary key      |
| `name`  | String(100) | Required         |
| `email` | String(150) | Required, unique |

**`games`**

| Column        | Type        | Notes       |
| ------------- | ----------- | ----------- |
| `id`          | Integer     | Primary key |
| `title`       | String(200) | Required    |
| `year`        | Integer     | Required    |
| `description` | String(200) | Required    |
| `genre`       | String(200) | Required    |
| `image_url`   | String(500) | Optional    |

**`platforms`**

| Column | Type        | Notes            |
| ------ | ----------- | ---------------- |
| `id`   | Integer     | Primary key      |
| `name` | String(100) | Required, unique |

**`game_platforms`** (join table)

| Column        | Type    | Notes                                     |
| ------------- | ------- | ----------------------------------------- |
| `game_id`     | Integer | Primary key, foreign key → `games.id`     |
| `platform_id` | Integer | Primary key, foreign key → `platforms.id` |

**`game_list`**

| Column    | Type       | Notes                              |
| --------- | ---------- | ---------------------------------- |
| `id`      | Integer    | Primary key                        |
| `user_id` | Integer    | Foreign key → `users.id`, required |
| `game_id` | Integer    | Foreign key → `games.id`, required |
| `status`  | String(50) | Defaults to `Backlog`              |
| `rating`  | Integer    | Optional (1–10)                    |
| `review`  | Text       | Optional                           |

### Relationships

- **One-to-many:** a `User` has many `GameList` entries.
- **One-to-many:** a `Game` can appear in many `GameList` entries.
- **Many-to-many:** `Game` ↔ `Platform`, implemented through the `game_platforms` table (a game can be on many platforms, and a platform has many games).

## Routes

| Method     | Route                        | Purpose                                                           |
| ---------- | ---------------------------- | ----------------------------------------------------------------- |
| GET        | `/`                          | **Read** – show all games and the add-game form.                  |
| POST       | `/game`                      | **Create** – add a new game.                                      |
| GET / POST | `/game/<id>`                 | **Update** – show the edit form / save changes to a game.         |
| POST       | `/game/<id>/delete`          | **Delete** – remove a game.                                       |
| GET        | `/gamelist`                  | **Read** – show the Game List.                                    |
| POST       | `/game/<id>/add-to-gamelist` | **Create** – add a game to the Game List.                         |
| GET / POST | `/gamelist/<id>`             | **Update** – show the edit form / save status, rating and review. |
| POST       | `/gamelist/<id>/delete`      | **Delete** – remove an entry from the Game List.                  |

## How It Works

### 1. Configuration and Database Connection

`app.py` reads the database address from the `DATABASE_URL` environment variable.

### 2. Tables and Seed Data

When the app starts, `db.create_all()` creates any missing tables, then the functions in `seed.py` add the demo user, platforms, example games and example Game List entries. Each seed function checks for existing records first, so restarting the app does not create duplicates.

### 3. Adding and Editing Games

Forms submit to Flask routes, which use the SQLAlchemy models to create or update `Game` records. Platform checkboxes create or replace the matching rows in the `game_platforms` join table.

### 4. The Game List

The app uses a single seeded demo user, so there is no login. "Add to Game List" creates a `GameList` row linking the demo user to the chosen game (a game can only be added once). Entries can then be edited, filtered by status or removed.

## Running the Project

1. Clone the repository and open the project folder.
2. Create and activate a virtual environment.
3. Install the dependencies.
4. Start the app in debug mode.

## Future Improvements

- **User Accounts:** Registration and login so each user has their own Game List.
- **Search and Add games via an API:** Search the game catalogue by title, genre or platform sourced through an API.

## Acknowledgements and Sources

- Flask, Flask-SQLAlchemy and SQLAlchemy documentation were used as references for routing, models and relationships.
- Game cover images are loaded from Steam's public network.
- AI was used as a assitant for this project. Generating Seed Data, troubleshooting, and helping with difficult code.

## Author

JimboJSlice

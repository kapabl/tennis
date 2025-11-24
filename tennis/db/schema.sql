-- Core tennis betting schema

CREATE TABLE IF NOT EXISTS players (
    player_id        SERIAL PRIMARY KEY,
    slug             TEXT UNIQUE NOT NULL,
    name             TEXT NOT NULL,
    country          TEXT NOT NULL,
    birth_date       DATE,
    hand             TEXT,
    height_cm        INT,
    created_at       TIMESTAMP DEFAULT NOW(),
    updated_at       TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS tournaments (
    tournament_id    SERIAL PRIMARY KEY,
    name             TEXT NOT NULL,
    level            TEXT NOT NULL,
    city             TEXT NOT NULL,
    country          TEXT NOT NULL,
    surface          TEXT NOT NULL,
    start_date       DATE NOT NULL,
    end_date         DATE NOT NULL,
    lat              FLOAT,
    lon              FLOAT,
    created_at       TIMESTAMP DEFAULT NOW(),
    updated_at       TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS matches (
    match_id         SERIAL PRIMARY KEY,
    player_id        INT NOT NULL REFERENCES players(player_id),
    opponent_id      INT NOT NULL REFERENCES players(player_id),
    tournament_id    INT NOT NULL REFERENCES tournaments(tournament_id),
    match_date       DATE NOT NULL,
    round            TEXT,
    result           TEXT CHECK (result IN ('W','L')),
    score            TEXT,
    sets             INT,
    games_won        INT,
    games_lost       INT,
    retired_flag     BOOL DEFAULT FALSE,
    match_length_min INT,
    created_at       TIMESTAMP DEFAULT NOW(),
    updated_at       TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_matches_player_date ON matches (player_id, match_date);
CREATE INDEX IF NOT EXISTS idx_matches_tournament ON matches (tournament_id);

CREATE TABLE IF NOT EXISTS odds (
    odds_id          SERIAL PRIMARY KEY,
    match_id         INT NOT NULL REFERENCES matches(match_id),
    bookmaker        TEXT NOT NULL,
    opening_price    FLOAT NOT NULL,
    closing_price    FLOAT,
    implied_open     FLOAT,
    implied_close    FLOAT,
    movement_strength FLOAT,
    last_update      TIMESTAMP DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_odds_match_book ON odds (match_id, bookmaker);

CREATE TABLE IF NOT EXISTS player_state (
    player_id                   INT NOT NULL REFERENCES players(player_id),
    as_of_date                  DATE NOT NULL,
    first_serve_pct             FLOAT,
    first_serve_points_won      FLOAT,
    second_serve_points_won     FLOAT,
    double_fault_rate           FLOAT,
    break_points_saved_pct      FLOAT,
    break_points_converted_pct  FLOAT,
    return_points_won           FLOAT,
    form_5_match_score          FLOAT,
    win_streak                  INT,
    surface_win_pct             FLOAT,
    volatility_index            FLOAT,
    updated_at                  TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (player_id, as_of_date)
);

CREATE TABLE IF NOT EXISTS fatigue_metrics (
    match_id                INT PRIMARY KEY REFERENCES matches(match_id),
    player_id               INT NOT NULL REFERENCES players(player_id),
    previous_match_date     DATE,
    rest_days               INT,
    previous_tournament_id  INT REFERENCES tournaments(tournament_id),
    travel_distance_km      FLOAT,
    match_load_index        FLOAT,
    back_to_back_weeks      INT,
    surface_change_penalty  FLOAT,
    fatigue_index           FLOAT,
    computed_at             TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS features (
    match_id                    INT PRIMARY KEY REFERENCES matches(match_id),
    player_id                   INT NOT NULL REFERENCES players(player_id),
    opponent_id                 INT NOT NULL REFERENCES players(player_id),
    tournament_id               INT NOT NULL REFERENCES tournaments(tournament_id),
    first_serve_pct             FLOAT,
    second_serve_points_won     FLOAT,
    double_fault_rate           FLOAT,
    break_points_saved_pct      FLOAT,
    return_points_won           FLOAT,
    break_points_converted_pct  FLOAT,
    serve_stddev                FLOAT,
    df_stddev                   FLOAT,
    scoreline_volatility        FLOAT,
    rest_days                   INT,
    travel_distance_km          FLOAT,
    fatigue_index               FLOAT,
    surface                     TEXT,
    surface_win_pct             FLOAT,
    surface_change_penalty      FLOAT,
    form_slope_serve            FLOAT,
    form_slope_return           FLOAT,
    win_streak                  INT,
    opening_implied_prob        FLOAT,
    closing_implied_prob        FLOAT,
    model_probability           FLOAT,
    ev                          FLOAT,
    updated_at                  TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS bets (
    bet_id          SERIAL PRIMARY KEY,
    match_id        INT NOT NULL REFERENCES matches(match_id),
    player_id       INT NOT NULL REFERENCES players(player_id),
    bookmaker       TEXT NOT NULL,
    price           FLOAT NOT NULL,
    implied_prob    FLOAT NOT NULL,
    model_prob      FLOAT NOT NULL,
    ev              FLOAT NOT NULL,
    rank            INT,
    created_at      TIMESTAMP DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_bets_match_book_player ON bets (match_id, bookmaker, player_id);


CREATE SCHEMA IF NOT EXISTS ai_swe_db;

CREATE TABLE IF NOT EXISTS ai_swe_db.column_profile (
    column_name VARCHAR(255),
    inferred_type VARCHAR(255),
    null_count INT,
    null_percentage FLOAT,
    distinct_count INT,
    sample_values VARCHAR(255),
    min_value FLOAT,
    max_value FLOAT,
    mean_value FLOAT,
    is_empty BOOLEAN,
    has_whitespace_values BOOLEAN,
    looks_numeric_but_is_text BOOLEAN
);

CREATE TABLE IF NOT EXISTS ai_swe_db.dataset (
    id VARCHAR(255) PRIMARY KEY,
    column_name VARCHAR(255),
    df FLOAT,
    created_timestamp TIMESTAMP,
    dataset_name VARCHAR(255),
    content_hash VARCHAR(255)
);

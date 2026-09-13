
CREATE SCHEMA IF NOT EXISTS ai_swe_db;

CREATE TABLE IF NOT EXISTS ai_swe_db.dataset (
    id VARCHAR(255) PRIMARY KEY,
    df_bytes BYTEA,
    profile_json TEXT,
    created_timestamp TIMESTAMP,
    dataset_name VARCHAR(255),
    content_hash VARCHAR(255)
);


CREATE TABLE IF NOT EXISTS ai_swe_db.column_profile (
    dataset_id VARCHAR(255) REFERENCES ai_swe_db.dataset(id),
    column_name VARCHAR(255),
    inferred_type VARCHAR(255),
    null_count INT,
    null_percentage FLOAT,
    distinct_count INT,
    sample_values TEXT,
    min_value FLOAT,
    max_value FLOAT,
    mean_value FLOAT,
    is_empty BOOLEAN,
    has_whitespace_values BOOLEAN,
    looks_numeric_but_is_text BOOLEAN,
    PRIMARY KEY (dataset_id, column_name)
);


CREATE TABLE patients (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(100),
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    gender VARCHAR(20),
    birth_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE observations (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(100),
    observation_type VARCHAR(100),
    observation_value VARCHAR(100),
    observation_date TIMESTAMP
);
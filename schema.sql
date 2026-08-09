-- MySQL Database Schema for Nail Disease Detection System

CREATE DATABASE IF NOT EXISTS nail_disease_db;
USE nail_disease_db;

-- Scan Logs Table
CREATE TABLE IF NOT EXISTS scan_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    filename VARCHAR(255) NOT NULL,
    model_used VARCHAR(50) NOT NULL,
    primary_prediction VARCHAR(100) NOT NULL,
    confidence_score FLOAT NOT NULL,
    inference_time_ms FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Disease Metadata Reference Table
CREATE TABLE IF NOT EXISTS disease_metadata (
    id INT AUTO_INCREMENT PRIMARY KEY,
    disease_name VARCHAR(100) UNIQUE NOT NULL,
    severity VARCHAR(50) NOT NULL,
    description TEXT NOT NULL,
    recommended_action TEXT NOT NULL
);

-- Seed Initial Metadata
INSERT IGNORE INTO disease_metadata (disease_name, severity, description, recommended_action) VALUES
('Healthy Nail', 'Normal', 'Uniform pinkish surface texture with intact cuticle.', 'Maintain clean and dry nails.'),
('Blue Finger', 'Warning', 'Cyanotic discoloration caused by poor blood oxygenation.', 'Keep hands warm; check SpO2 oxygen levels.'),
('Clubbing', 'Warning', 'Bulbous enlargement of fingertips with downward nail curve.', 'Schedule a cardiopulmonary medical examination.'),
('Pitting', 'Warning', 'Punctate depressions stemming from defective keratinization.', 'Dermatological assessment for Psoriasis.'),
('Onychogryphosis', 'High Risk', 'Hypertrophic thickening resulting in a ram horn shape.', 'Seek professional podiatric/dermatological debridement.'),
('Acral Lentiginous Melanoma', 'Critical', 'Subungual dark longitudinal band (melanonychia).', 'URGENT DERMATOLOGY EVALUATION FOR BIOPSY.');

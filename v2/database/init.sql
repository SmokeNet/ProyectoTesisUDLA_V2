CREATE DATABASE IF NOT EXISTS observabilidad_v2
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

USE observabilidad_v2;

CREATE TABLE IF NOT EXISTS schema_metadata (
  version VARCHAR(20) NOT NULL PRIMARY KEY,
  applied_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  description VARCHAR(255) NOT NULL
) ENGINE=InnoDB;

INSERT IGNORE INTO schema_metadata (version, description)
VALUES ('001', 'Esquema inicial V2; tablas de dominio creadas por SQLAlchemy');

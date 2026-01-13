USE Utilizatori;

CREATE TABLE UTILIZATORI (
  id INT PRIMARY KEY AUTO_INCREMENT,
  email VARCHAR(50) NOT NULL UNIQUE,
  parola VARCHAR(255) NOT NULL,
  rol ENUM('admin', 'event-owner', 'client', 'service') NOT NULL
);

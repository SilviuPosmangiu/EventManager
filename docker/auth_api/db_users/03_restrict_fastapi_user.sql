
REVOKE ALL PRIVILEGES ON `Utilizatori`.* FROM 'fastapi_user'@'%';
GRANT SELECT, INSERT, UPDATE, DELETE ON `Utilizatori`.* TO 'fastapi_user'@'%';

FLUSH PRIVILEGES;
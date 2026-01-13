
REVOKE ALL PRIVILEGES ON `Date`.* FROM 'fastapi_user'@'%';
GRANT SELECT, INSERT, UPDATE, DELETE ON `Date`.* TO 'fastapi_user'@'%';

FLUSH PRIVILEGES;
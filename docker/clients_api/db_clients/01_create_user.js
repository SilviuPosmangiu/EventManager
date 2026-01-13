
const dbName = "Clienti";
const username = "fastapi_user";
const password = "fastapi";

const db = db.getSiblingDB(dbName);

try {
  db.createUser({
    user: username,
    pwd: password,
    roles: [ { role: "readWrite", db: dbName } ]
  });
  print(`Created user ${username} on DB ${dbName}`);
} catch (e) {
  print(`Could not create user: ${e}`);
}

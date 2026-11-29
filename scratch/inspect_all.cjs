const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function inspectAll() {
  await mongoose.connect(uri);
  const db = mongoose.connection.db;

  const collections = await db.listCollections().toArray();
  console.log("Collections:", collections.map(c => c.name));

  const users = await db.collection('users').find({}).toArray();
  console.log("Full Users:", users);

  // Check if there are other databases on this cluster
  const adminDb = db.admin();
  const dbs = await adminDb.listDatabases();
  console.log("Databases on cluster:", dbs.databases.map(d => d.name));

  await mongoose.disconnect();
}

inspectAll().catch(console.error);

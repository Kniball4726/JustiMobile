const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function touchCatalog() {
  await mongoose.connect(uri);
  const db = mongoose.connection.db;
  const now = new Date();
  
  const prodRes = await db.collection('products').updateMany(
    {},
    { $set: { updatedAt: now } }
  );
  console.log(`Updated ${prodRes.modifiedCount} products with current timestamp (${now.toISOString()})`);

  const catRes = await db.collection('categories').updateMany(
    {},
    { $set: { updatedAt: now } }
  );
  console.log(`Updated ${catRes.modifiedCount} categories with current timestamp (${now.toISOString()})`);

  await mongoose.disconnect();
}

touchCatalog().catch((err) => {
  console.error(err);
  process.exit(1);
});

const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function assignUltraTechTenant() {
  await mongoose.connect(uri);
  const now = new Date();
  const companyId = new mongoose.Types.ObjectId('6af39aa09576577c327354fc');

  // 1. Get the company document from ventas_pos_test
  const testDb = mongoose.connection.useDb('ventas_pos_test').db;
  const companyDoc = await testDb.collection('companies').findOne({ _id: companyId });
  console.log("Found company in testDb:", companyDoc ? companyDoc.name : 'NOT FOUND');

  // 2. Ensure company exists in ventas_pos
  const prodDb = mongoose.connection.useDb('ventas_pos').db;
  if (companyDoc) {
    await prodDb.collection('companies').updateOne(
      { _id: companyId },
      { $set: { ...companyDoc, updatedAt: now } },
      { upsert: true }
    );
    console.log("Upserted company into ventas_pos");
  }

  // 3. Update both databases
  for (const dbName of ['ventas_pos', 'ventas_pos_test']) {
    const db = mongoose.connection.useDb(dbName).db;
    
    // Assign companyId to all products
    const prodRes = await db.collection('products').updateMany(
      {},
      {
        $set: {
          companyId: companyId,
          updatedAt: now
        }
      }
    );
    console.log(`[${dbName}] Assigned companyId to ${prodRes.matchedCount} products (modified: ${prodRes.modifiedCount})`);

    // Assign companyId to all categories
    const catRes = await db.collection('categories').updateMany(
      {},
      {
        $set: {
          companyId: companyId,
          updatedAt: now
        }
      }
    );
    console.log(`[${dbName}] Assigned companyId to ${catRes.matchedCount} categories (modified: ${catRes.modifiedCount})`);

    // Assign companyId to non-MASTER users if they don't have it
    const userRes = await db.collection('users').updateMany(
      { role: { $ne: 'MASTER' } },
      {
        $set: {
          companyId: companyId,
          companyName: 'UltraTech Carreras',
          updatedAt: now
        }
      }
    );
    console.log(`[${dbName}] Assigned companyId to ${userRes.matchedCount} users`);
  }

  // 4. Verify in both DBs
  for (const dbName of ['ventas_pos', 'ventas_pos_test']) {
    const db = mongoose.connection.useDb(dbName).db;
    const pCount = await db.collection('products').countDocuments({ companyId: companyId });
    const cCount = await db.collection('categories').countDocuments({ companyId: companyId });
    const uCount = await db.collection('users').countDocuments({ companyId: companyId });
    console.log(`[VERIFY ${dbName}] Products with UltraTech: ${pCount}, Categories: ${cCount}, Users: ${uCount}`);
  }

  await mongoose.disconnect();
  console.log("Done successfully!");
}

assignUltraTechTenant().catch((err) => {
  console.error("Error:", err);
  process.exit(1);
});

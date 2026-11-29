const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function searchUltraTech() {
  await mongoose.connect(uri);
  
  for (const dbName of ['ventas_pos', 'ventas_pos_test']) {
    const db = mongoose.connection.useDb(dbName).db;
    const cols = await db.listCollections().toArray();
    console.log(`=== DB: ${dbName} ===`);
    for (const colInfo of cols) {
      const col = db.collection(colInfo.name);
      const count = await col.countDocuments();
      const match = await col.findOne({ $text: { $search: "Ultra" } }).catch(() => null);
      const matchRegex = await col.findOne({
        $or: [
          { name: /ultra/i },
          { companyName: /ultra/i },
          { brand: /ultra/i },
          { description: /ultra/i },
          { title: /ultra/i }
        ]
      }).catch(() => null);
      if (matchRegex) {
        console.log(`Found "ultra" in ${dbName}.${colInfo.name}:`, matchRegex._id, matchRegex.name || matchRegex.companyName);
      }
      console.log(`  ${colInfo.name}: ${count} docs`);
    }
  }

  await mongoose.disconnect();
}

searchUltraTech().catch(console.error);

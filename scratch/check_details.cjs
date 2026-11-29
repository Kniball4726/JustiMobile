const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function checkDetails() {
  await mongoose.connect(uri);
  
  for (const dbName of ['ventas_pos', 'ventas_pos_test']) {
    const db = mongoose.connection.useDb(dbName).db;
    const prodCount = await db.collection('products').countDocuments();
    const catCount = await db.collection('categories').countDocuments();
    const company = await db.collection('companies').findOne({ name: /ultra/i });
    console.log(`[${dbName}] Products: ${prodCount}, Categories: ${catCount}, Company:`, company ? company._id : 'NONE');
  }

  await mongoose.disconnect();
}

checkDetails().catch(console.error);

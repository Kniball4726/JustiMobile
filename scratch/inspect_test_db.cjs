const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function inspectTestDb() {
  await mongoose.connect(uri);
  const db = mongoose.connection.useDb('ventas_pos_test').db;

  const users = await db.collection('users').find({}).toArray();
  console.log("Users in ventas_pos_test:", JSON.stringify(users, null, 2));

  const companiesCol = db.collection('companies');
  const companies = await companiesCol.find({}).toArray();
  console.log("Companies in ventas_pos_test:", JSON.stringify(companies, null, 2));

  const sampleProd = await db.collection('products').findOne({});
  console.log("Sample prod in ventas_pos_test:", sampleProd);

  await mongoose.disconnect();
}

inspectTestDb().catch(console.error);

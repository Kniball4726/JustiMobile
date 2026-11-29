const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function inspectCompanies() {
  await mongoose.connect(uri);
  const db = mongoose.connection.db;
  
  const companies = await db.collection('companies').find({}).toArray();
  console.log("Companies in DB:", JSON.stringify(companies, null, 2));

  const users = await db.collection('users').find({}, { projection: { username: 1, role: 1, companyId: 1 } }).toArray();
  console.log("Users in DB:", JSON.stringify(users, null, 2));

  await mongoose.disconnect();
}

inspectCompanies().catch(console.error);

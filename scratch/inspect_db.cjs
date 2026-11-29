const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function inspectDb() {
  try {
    await mongoose.connect(uri, { serverSelectionTimeoutMS: 8000 });
    console.log("Connected to MongoDB Atlas!");

    const db = mongoose.connection.db;
    const collections = await db.listCollections().toArray();
    console.log("Collections:", collections.map(c => c.name));

    // Check companies
    const companies = await db.collection('companies').find({}).toArray();
    console.log(`\nCompanies count: ${companies.length}`);
    companies.forEach(c => console.log(`  - Company: _id=${c._id}, name="${c.name}", isDefault=${c.isDefault}, status=${c.status}`));

    // Check users
    const users = await db.collection('users').find({}).toArray();
    console.log(`\nUsers count: ${users.length}`);
    users.forEach(u => console.log(`  - User: email="${u.email}", role="${u.role}", companyId=${u.companyId}`));

    // Check products
    const totalProducts = await db.collection('products').countDocuments();
    console.log(`\nTotal products count: ${totalProducts}`);

    const sampleProducts = await db.collection('products').find({}).limit(5).toArray();
    sampleProducts.forEach(p => console.log(`  - Product: name="${p.name}", sku="${p.sku}", companyId=${p.companyId}, isActive=${p.isActive}`));

    // Check products by companyId
    const companyIdGroups = await db.collection('products').aggregate([
      { $group: { _id: "$companyId", count: { $sum: 1 } } }
    ]).toArray();
    console.log("\nProducts grouped by companyId:", companyIdGroups);

    // Check categories
    const totalCategories = await db.collection('categories').countDocuments();
    console.log(`\nTotal categories count: ${totalCategories}`);
    const categoriesGroups = await db.collection('categories').aggregate([
      { $group: { _id: "$companyId", count: { $sum: 1 } } }
    ]).toArray();
    console.log("Categories grouped by companyId:", categoriesGroups);

    // Check customers
    const totalCustomers = await db.collection('customers').countDocuments();
    console.log(`\nTotal customers count: ${totalCustomers}`);
    const customerGroups = await db.collection('customers').aggregate([
      { $group: { _id: "$companyId", count: { $sum: 1 } } }
    ]).toArray();
    console.log("Customers grouped by companyId:", customerGroups);

    await mongoose.disconnect();
  } catch (err) {
    console.error("Error inspecting DB:", err.message);
  }
}

inspectDb();

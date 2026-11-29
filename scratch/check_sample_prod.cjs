const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos?retryWrites=true&w=majority";

async function checkProducts() {
  await mongoose.connect(uri);
  const db = mongoose.connection.db;
  const p = await db.collection('products').findOne({});
  console.log("Sample product fields:", Object.keys(p));
  console.log("Sample product:", {
    _id: p._id,
    name: p.name,
    sku: p.sku,
    isActive: p.isActive,
    companyId: p.companyId,
    createdAt: p.createdAt,
    updatedAt: p.updatedAt,
  });

  const nullCompanyProducts = await db.collection('products').countDocuments({
    $or: [{ companyId: { $exists: false } }, { companyId: null }]
  });
  console.log("Products with null/undefined companyId:", nullCompanyProducts);

  const activeProducts = await db.collection('products').countDocuments({ isActive: true });
  console.log("Active products:", activeProducts);

  // Check categories
  const cat = await db.collection('categories').findOne({});
  console.log("Sample category:", cat);

  await mongoose.disconnect();
}

checkProducts();

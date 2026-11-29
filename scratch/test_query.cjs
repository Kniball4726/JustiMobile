const mongoose = require('../backend/node_modules/mongoose');

const uri = "mongodb+srv://devpasteur731_db_user:YVhBQwGBY4Ht6snO@ventas.lxgnnhl.mongodb.net/ventas_pos_test?retryWrites=true&w=majority";

async function testQuery() {
  await mongoose.connect(uri);
  const db = mongoose.connection.db;
  const companyObjId = new mongoose.Types.ObjectId('6af39aa09576577c327354fc');

  // Query as ProductsService.findAllProducts does
  const products = await db.collection('products').find({
    isActive: true,
    $or: [
      { companyId: companyObjId },
      { companyId: null },
      { companyId: { $exists: false } }
    ]
  }).toArray();
  console.log("findAllProducts count with UltraTech companyId:", products.length);

  // Query as CatalogSyncService does
  const deltaProducts = await db.collection('products').find({
    $or: [
      { companyId: companyObjId },
      { companyId: null },
      { companyId: { $exists: false } }
    ]
  }).toArray();
  console.log("syncCatalog count with UltraTech companyId:", deltaProducts.length);

  console.log("First product sample:", {
    _id: products[0]._id,
    sku: products[0].sku,
    name: products[0].name,
    companyId: products[0].companyId,
    updatedAt: products[0].updatedAt
  });

  await mongoose.disconnect();
}

testQuery().catch(console.error);

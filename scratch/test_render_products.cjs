const jwt = require('../backend/node_modules/jsonwebtoken');
const https = require('https');

const secret = 'justimobile_dev_access_secret_key_2026_pos_crm';
const payload = {
  sub: '6af1b01061bd2fd077b8c8b1',
  email: 'admin@justimobile.com',
  fullName: 'Administrador General',
  role: 'ADMIN',
  branch: 'LOCALES',
  companyId: null,
};

const token = jwt.sign(payload, secret, { expiresIn: '1h' });
console.log("Generated token:", token.substring(0, 30) + '...');

const req = https.request('https://justimobileapi.onrender.com/api/v1/catalog/products', {
  method: 'GET',
  headers: {
    'Authorization': `Bearer ${token}`
  }
}, (res) => {
  let body = '';
  res.on('data', chunk => body += chunk);
  res.on('end', () => {
    console.log("Status:", res.statusCode);
    try {
      const data = JSON.parse(body);
      if (Array.isArray(data)) {
        console.log(`Found ${data.length} products on Render!`);
        if (data.length > 0) {
          console.log("First product:", data[0].name, data[0].sku);
        }
      } else {
        console.log("Response body:", data);
      }
    } catch {
      console.log("Raw body:", body.substring(0, 300));
    }
  });
});

req.on('error', (err) => console.error("Request error:", err.message));
req.end();

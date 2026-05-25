const fs = require('fs');
const required = ['index.html','src/styles.css','src/app.js','design-system/tokens.css'];
const missing = required.filter((file)=>!fs.existsSync(file));
if (missing.length) {
  console.error('Build failed. Missing:', missing.join(', '));
  process.exit(1);
}
console.log('Build passed. Static prototype is ready. Open index.html or run npm run start.');

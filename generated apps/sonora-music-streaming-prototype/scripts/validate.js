const fs = require('fs');
const html = fs.readFileSync('index.html','utf8');
const css = fs.readFileSync('src/styles.css','utf8') + '\n' + fs.readFileSync('design-system/tokens.css','utf8');
const js = fs.readFileSync('src/app.js','utf8');
const checks = [
  ['Roboto font', css.includes('Roboto')],
  ['Primary yellow #FFD60A', css.includes('#FFD60A')],
  ['Hash router', js.includes('location.hash')],
  ['Splash Screen', js.includes('Splash Screen')],
  ['Welcome Screen', js.includes('Welcome Screen')],
  ['Login', js.includes('Login')],
  ['Sign Up', js.includes('Sign Up')],
  ['Music Preferences', js.includes('Music Preferences')],
  ['Home', js.includes('Home')],
  ['Search Results', js.includes('Search Results')],
  ['Full Music Player', js.includes('Full Music Player')],
  ['Offline Mode', js.includes('Offline Mode')],
  ['Error State', js.includes('Error State')]
];
const failed = checks.filter(([,ok])=>!ok);
if (failed.length) {
  console.error('Validation failed:', failed.map(([name])=>name).join(', '));
  process.exit(1);
}
console.log('Validation passed. Prototype covers requested screens and design tokens.');

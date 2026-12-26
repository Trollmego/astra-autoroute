const assert = require('node:assert/strict');
const preview = require('../docs/route');
for(const [input, level] of [['fix typo','Low'],['Add CSV export','Medium'],['Review a payment','High'],['Fix it','Clarify'],['@max Fix a typo','Max'],['Run across systems','XHigh']]) {
  assert.equal(preview(input).level,level);
}
assert.deepEqual(preview('Add a file. Keep the order.').keep,['Keep the order.']);
assert.equal(preview('Add a database', 'Quality').level,'High');
assert.equal(preview('Add a database','Balanced').level,'Medium');
assert.throws(()=>preview('  '));
console.log('Preview checks passed');

// Run the calculator functions from the HTML without a browser.
const assert = require('node:assert/strict');
const src = require('node:fs').readFileSync(__dirname+'/index.html','utf8');
const run = new Function(src.split('<script>')[1].split("$('#language').onclick")[0]+
  'return (i,values,rtl=false)=>{tab=i;data[i]=values;ar=rtl;return calculate().map(row=>row[1])}')();
assert.deepEqual(run(0,['1000','15',0]),['SAR 1,150.00','SAR 1,000.00','SAR 150.00']);
assert.deepEqual(run(0,['١٬١٥٠٫٠٠','١٥',1],true),['SAR 1,000.00','SAR 1,150.00','SAR 150.00']);
assert.equal(run(0,['0.04','15',1])[0],'SAR 0.03');
assert.deepEqual(run(1,['800','1000']),['SAR 200.00','20.00%','25.00%']);
assert.deepEqual(run(1,['800','0']),['SAR -800.00','—','-100.00%']);
assert.equal(run(2,['1000','10','15'])[0],'SAR 1,035.00');
assert.equal(run(2,['1000','100','15'])[0],'SAR 0.00');
for(const v of ['-1','','1.222','2,34','bad'])assert.deepEqual(run(0,[v,'15',0]),[]);
assert.deepEqual(run(0,['1','101',0]),[]);
console.log('All calculation checks passed');

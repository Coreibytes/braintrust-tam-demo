/* ROI model: pure function so the page and the tests use the same math. */
function roiCalc(v){
  const incidents=v.rel*v.esc*v.catch, avoid=incidents*v.cost;
  const hours=v.rel*v.hrs*v.auto, save=hours*v.rate, total=avoid+save, net=total-v.plat;
  return {incidents,avoid,hours,save,total,net,paybackMonths:net>0?v.plat/total*12:null};
}
if(typeof module!=="undefined")module.exports={roiCalc};

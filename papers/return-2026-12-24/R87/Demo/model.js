"use strict";
const SignModel=(()=>{
  const masks=Object.freeze([0,1,2,5,10,12]);
  const states=Object.freeze(Array.from({length:32},(_,j)=>j));
  function majority(bits){
    let n=0;
    while(bits){n+=bits&1;bits>>>=1}
    return n>=3;
  }
  function history(original,steps=6){
    if(!states.includes(original)||!Number.isInteger(steps)||steps<0||steps>6)
      throw new RangeError("Use a five-sign pattern and zero to six questions.");
    let candidates=states;
    const rows=[{states:candidates}];
    for(const mask of masks.slice(0,steps)){
      const reply=majority(original^mask);
      candidates=candidates.filter(x=>majority(x^mask)===reply);
      rows.push({mask,reply,states:candidates});
    }
    return rows;
  }
  return {masks,states,majority,history};
})();
if(typeof module!=="undefined")module.exports=SignModel;

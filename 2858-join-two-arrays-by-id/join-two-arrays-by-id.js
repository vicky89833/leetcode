/**
 * @param {Array} arr1
 * @param {Array} arr2
 * @return {Array}
 */
var join = function(arr1, arr2) {
    // sort arr1 and arr2 with id 
    // create a new arr and  add ids one by one
    let arr =[ ...arr1, ...arr2];
    let res= {};
    for( let obj of arr){
       console.log(obj)
       const id= obj.id;
       if (res[id]){
        res[id]={ ...res[id], ...obj }

       }else{
        res[id]=obj;

       }
    }

    return Object.values(res);
};
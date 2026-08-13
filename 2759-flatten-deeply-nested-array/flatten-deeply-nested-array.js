/**
 * @param {Array} arr
 * @param {number} depth
 * @return {Array}
 */
var flat = function (arr, n) {
    
    let result = arr;

    while(n>0){
        const val= []
        for ( let i=0; i< result.length;i++){
            if ( Array.isArray(result[i])){
                val.push(...result[i]);
            }else{
                val.push(result[i]);
            }
        }
        n= n-1;
        result= val;
    }
    return result;
    
};
//  f(a,n)->[7, 8, [9, 10, 11], 12]
//  f(a,n)->[7], [ 8, [9, 10, 11], 12]
// [7, 8], [  [9, 10, 11], 12]
// [7, 8], [9, 10, 11] [   12]
// [7, 8, 9,], [ 10, 11] [   12]
// [7, 8, 9, 10,], [  11] [   12]
// [7, 8, 9, 10, 11],  [   12]
// [7, 8, 9, 10, 11,  12]
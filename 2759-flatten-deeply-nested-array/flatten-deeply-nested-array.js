/**
 * @param {Array} arr
 * @param {number} depth
 * @return {Array}
 */
var flat = function (arr, n) {
    
    if ( n == 0) return arr;
    if (  !Array.isArray(arr) ){
        return arr
    }
    const result =[]
    for( let i=0; i<arr.length; i++){
        if (Array.isArray(arr[i])){
           result.push(...flat(arr[i],n-1))
        }else{
            result.push(arr[i])
        }
        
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
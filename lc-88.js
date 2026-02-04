nums1 = [1,2,3,0,0,0];
m = 3, nums2 = [2,5,6], n = 3

/**
 * @param {number[]} nums1
 * @param {number} m
 * @param {number[]} nums2
 * @param {number} n
 * @return {void} Do not return anything, modify nums1 in-place instead.
 */
var merge = function(nums1, m, nums2, n) {
    let index1 = m;
    let index2 = n;
    let backcounter = m+n-1;
    for(let i = backcounter; i>=0; i--)
    {
        if(nums1[index1]>=nums2[index2])
        {
            nums1[i] = nums1[index1];
            index1--;
        }
        else  
        {
            nums1[i] = nums2[index2];
            index2--;
        }
    }
};

console.log('Hey');
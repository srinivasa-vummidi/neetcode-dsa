class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    singleNumber(nums: number[]): number {
        const hash = {};

        for(let i =0;i<nums.length;i++){
            const num = nums[i];
            if(hash[num]){
                hash[num] += 1;
            } else {
                hash[num] = 1;
            }
        }

        for(let i =0;i<nums.length;i++){
            const num = nums[i];
            if(hash[num] === 1){
                return num;
            }
        }
    }
}

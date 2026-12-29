class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    singleNumber(nums: number[]): number {
        const hash = {};

        for(const num of nums){
            if(hash[num]){
                hash[num] += 1;
            } else {
                hash[num] = 1;
            }
        }

        for(const num of nums){
            if(hash[num] === 1){
                return num;
            }
        }
    }
}

class Solution {
    /**
     * @param {number[]} nums
     * @param {number} val
     * @return {number}
     */
    removeElement(nums: number[], val: number): number {
        let x : number = 0;
        for(let i = 0;i<nums.length;i++){
            if(nums[i] !== val){
                nums[x] = nums[i];
                x += 1;
            }
        }
        return x;
    }
}
